-- PDF-only front-matter layout.
-- The HTML manuscript renderer continues to consume the unchanged prepared Markdown.
-- The title, series label, metadata paragraph, and abstract are transformed only
-- for Pandoc's LaTeX writer; the remaining manuscript keeps the normal text measure.

local function raw(text)
  return pandoc.RawBlock("latex", text)
end

local function centred(block, prefix, suffix)
  return {
    raw("\\begin{center}\n" .. prefix),
    pandoc.Para(block.content),
    raw(suffix .. "\\par\n\\end{center}")
  }
end

local function abstract_block(block)
  return {
    raw("\\begin{center}\n\\begin{minipage}{0.90\\textwidth}\n\\small\\RaggedRight"),
    block,
    raw("\\par\n\\end{minipage}\n\\end{center}")
  }
end

local function set_metric_catalogue_widths(tbl)
  local header = {}
  if tbl.head and tbl.head.rows and tbl.head.rows[1] then
    for _, cell in ipairs(tbl.head.rows[1].cells) do
      table.insert(header, pandoc.utils.stringify(cell.contents))
    end
  end

  local heading = table.concat(header, "|")
  if heading == "ID|Kanonický název metriky|Český název|Kanonický textový popis – české znění" then
    tbl.colspecs = {
      {pandoc.AlignLeft, 0.06},
      {pandoc.AlignLeft, 0.25},
      {pandoc.AlignLeft, 0.21},
      {pandoc.AlignLeft, 0.48}
    }
  elseif heading == "Diagnostika|Pozitivní testovací případ|Negativní testovací případ|Testovací případ chybějícího mapování|Příklady referencí na důkazy" then
    tbl.colspecs = {
      {pandoc.AlignLeft, 0.15},
      {pandoc.AlignLeft, 0.17},
      {pandoc.AlignLeft, 0.17},
      {pandoc.AlignLeft, 0.22},
      {pandoc.AlignLeft, 0.29}
    }
  elseif heading == "ID|Metric|Status|Primary observation" then
    -- Give the machine-readable status field room to wrap without touching
    -- the observation column; the short ID column does not need 25% of the table.
    tbl.colspecs = {
      {pandoc.AlignLeft, 0.07},
      {pandoc.AlignLeft, 0.23},
      {pandoc.AlignLeft, 0.30},
      {pandoc.AlignLeft, 0.40}
    }
  elseif heading == "Diagnostic|Positive fixture|Negative fixture|Missing-mapping fixture|Evidence refs (examples)" then
    -- Evidence identifiers are the longest content in this CMPA table.
    -- Reserve a wider final column while retaining enough room for diagnostic labels
    -- and fixture-state values.
    tbl.colspecs = {
      {pandoc.AlignLeft, 0.16},
      {pandoc.AlignLeft, 0.16},
      {pandoc.AlignLeft, 0.16},
      {pandoc.AlignLeft, 0.16},
      {pandoc.AlignLeft, 0.36}
    }
  end

  return tbl
end

local function insert_contents_pages(out)
  -- The abstract/keywords block is followed by a dedicated contents page.
  out:insert(raw("\\newpage"))
  out:insert(raw("\\tableofcontents"))
  out:insert(raw("\\newpage"))
end

local METRIC_EQUATION_LABELS = {
  SCI = true, DE = true, IC = true, LCD = true, PPR = true,
  NMC = true, ERQ = true, CLC = true, NME = true, LCov = true
}

local function append_body_block(out, block, next_block)
  -- A bold, standalone metric ID followed by display mathematics is one
  -- typographic unit. Do not leave its label orphaned at the page bottom.
  if block.t == "Para" and #block.content == 1
    and block.content[1].t == "Strong"
    and next_block and next_block.t == "Para"
    and #next_block.content == 1
    and next_block.content[1].t == "Math"
    and next_block.content[1].mathtype == "DisplayMath" then
    local label = pandoc.utils.stringify(block):match("^%s*([%w]+):%s*$")
    if label and METRIC_EQUATION_LABELS[label] then
      out:insert(raw("\\Needspace{7\\baselineskip}"))
    end
  end
  -- Markdown reserves level 1 for the document title and level 2 for the
  -- subtitle/abstract. Shift body headings so primary sections become \section.
  if block.t == "Header" then
    block.level = math.max(1, block.level - 1)
  elseif block.t == "Para"
    and #block.content == 1
    and block.content[1].t == "Math"
    and block.content[1].mathtype == "InlineMath" then
    -- Several metric specifications store a complete formula as a one-item
    -- paragraph using inline delimiters. In the PDF these are equations, not
    -- prose fragments, so promote only these standalone formula paragraphs
    -- to centred display mathematics. Inline maths inside prose stays inline.
    local formula = block.content[1]
    out:insert(pandoc.Para({pandoc.Math("DisplayMath", formula.text)}))
    return
  end
  out:insert(block)
end

function Pandoc(doc)
  local out = pandoc.List()
  local stage = "title"

  for index, block in ipairs(doc.blocks) do
    if stage == "title" and block.t == "Header" and block.level == 1 then
      out:extend(centred(block, "{\\LARGE\\mdseries", "}"))
      stage = "subtitle"

    elseif stage == "subtitle" and block.t == "Header" and block.level == 2 then
      out:extend(centred(block, "{\\Large\\mdseries", "}"))
      stage = "metadata"

    elseif stage == "metadata" and block.t == "Para" then
      out:insert(raw("\\vspace{0.4em}\n\\begin{center}\n\\small"))
      out:insert(block)
      out:insert(raw("\\end{center}\n\\vspace{0.25em}"))
      stage = "abstract-heading"

    elseif stage == "abstract-heading" and block.t == "HorizontalRule" then
      -- The arXiv-style front matter does not use a divider below the metadata.
      -- Keep looking for the Abstract heading.

    elseif stage == "abstract-heading"
      and block.t == "Header"
      and block.level == 2
      and pandoc.utils.stringify(block):match("^%s*Abstrakt%s*$") then
      out:extend(centred(block, "{\\normalsize\\bfseries", "}"))
      stage = "abstract-body"

    elseif stage == "abstract-body" and block.t == "Para" then
      out:extend(abstract_block(block))
      stage = "after-abstract"

    elseif stage == "after-abstract" then
      local is_keywords = block.t == "Para"
        and pandoc.utils.stringify(block):match("^%s*Klíčová slova:%s*")
      if is_keywords then
        out:insert(raw("\\vspace{0.25em}"))
        out:insert(block)
        insert_contents_pages(out)
        stage = "body"
      else
        insert_contents_pages(out)
        stage = "body"
        append_body_block(out, block, doc.blocks[index + 1])
      end

    elseif stage == "body" then
      append_body_block(out, block, doc.blocks[index + 1])

    else
      out:insert(block)
    end
  end

  -- A defensive fallback for a manuscript with no separate keyword paragraph.
  if stage == "after-abstract" then
    insert_contents_pages(out)
  end

  local result = pandoc.Pandoc(out, doc.meta)
  return result:walk({Table = set_metric_catalogue_widths})
end
