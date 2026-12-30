-- 把本 skill 產出的 HTML 轉成 Markdown。用法：
--   pandoc doc.html -f html -t gfm-raw_html --wrap=none --lua-filter=scripts/html2md.lua -o doc.md
-- 無法無損轉換的地方會寫進 stderr，不會默默丟掉。
local stringify = pandoc.utils.stringify
local trust
local source_urls = {}

local function warn(msg) io.stderr:write('html2md: ' .. msg .. '\n') end
local function quote(s) return '"' .. s:gsub('\\', '\\\\'):gsub('"', '\\"') .. '"' end
local function is_svg(img) return img.src:match('^data:image/svg') ~= nil end

local function has_svg(block)
  local found = false
  pandoc.walk_block(pandoc.Div({ block }), { Image = function(i) found = found or is_svg(i) end })
  return found
end

-- GitHub 的錨點規則交給 pandoc 自己算，重複標題補 -1、-2
local function slugger()
  local seen = {}
  return function(header)
    local doc = pandoc.read('# ' .. stringify(header.content), 'gfm+gfm_auto_identifiers')
    local base = doc.blocks[1] and doc.blocks[1].identifier or ''
    local n = seen[base]
    seen[base] = (n or 0) + 1
    return n and (base .. '-' .. n) or base
  end
end

-- 每個 id 對應到它所在（或緊接其後）的標題，因為 Markdown 只剩標題有錨點
local function anchors(doc)
  local map, pending, last, slug = {}, {}, nil, slugger()
  doc:walk({
    traverse = 'topdown',
    Block = function(b)
      if b.t == 'Header' then
        last = slug(b)
        if b.identifier ~= '' then map[b.identifier] = last end
        for _, id in ipairs(pending) do map[id] = last end
        pending = {}
      elseif b.t == 'Div' and b.identifier ~= '' then
        local first = b.content[1]
        if first and first.t == 'Header' then table.insert(pending, b.identifier)
        else map[b.identifier] = last end
      elseif b.identifier and b.identifier ~= '' then
        map[b.identifier] = last
      end
    end,
    Inline = function(i)
      if i.identifier and i.identifier ~= '' then map[i.identifier] = last end
    end,
  })
  return map
end

-- 獨立的 .svg 讀不到頁面的 CSS 變數，所以把 var(--x) 換成固定外殼裡的值
local tokens
-- HTML reader 會把名稱轉成小寫，但獨立的 SVG 是 XML，大小寫不對就失效
local camel = {}
for name in ([[
  viewBox preserveAspectRatio refX refY markerWidth markerHeight markerUnits gradientUnits gradientTransform
  spreadMethod patternUnits patternContentUnits patternTransform clipPathUnits maskUnits maskContentUnits
  pathLength startOffset textLength lengthAdjust stdDeviation filterUnits primitiveUnits baseFrequency numOctaves
  tableValues attributeName repeatCount repeatDur keyTimes keySplines calcMode
  linearGradient radialGradient clipPath textPath foreignObject animateTransform animateMotion
  feGaussianBlur feOffset feMerge feMergeNode feBlend feFlood feComposite feColorMatrix feDropShadow
]]):gmatch('%S+') do camel[name:lower()] = name end

local function standalone(svg)
  -- 只改 tag 內的元素名與屬性名，不碰文字
  svg = svg:gsub('<[^<>]+>', function(tag)
    tag = tag:gsub('^(</?)(%w+)', function(open, name) return open .. (camel[name] or name) end)
    return (tag:gsub('(%s)(%a+)(=")', function(space, name, eq) return space .. (camel[name] or name) .. eq end))
  end)
  if not tokens then
    tokens = {}
    local dir = pandoc.path.directory(PANDOC_SCRIPT_FILE)
    local shell = io.open(pandoc.path.join({ dir, '..', 'assets', 'shell.html' }))
    if shell then
      for name, value in shell:read('a'):match(':root{(.-)}'):gmatch('(%-%-[%w-]+):([^;]+);') do
        tokens[name] = value:gsub('"', "'")
      end
      shell:close()
    end
  end
  svg = svg:gsub('var%((%-%-[%w-]+)%)', tokens)
  if svg:find('var(--', 1, true) then warn('SVG 用了固定外殼沒有的 CSS 變數') end
  if not svg:match('^%s*<svg[^>]*xmlns=') then
    svg = svg:gsub('<svg', '<svg xmlns="http://www.w3.org/2000/svg"', 1)
  end
  return svg
end

-- 把 SVG 存到 <輸出檔名>.assets/，回傳相對路徑
local saved = 0
local function save_svg(src, caption)
  local output = PANDOC_STATE.output_file
  if not output then
    warn('沒有用 -o 指定輸出檔，SVG 未存檔：' .. caption)
    return nil
  end
  saved = saved + 1
  local folder = pandoc.path.split_extension(pandoc.path.filename(output)) .. '.assets'
  local target = pandoc.path.join({ pandoc.path.directory(output), folder })
  local name = 'figure-' .. saved .. '.svg'
  local _, contents = pandoc.mediabag.fetch(src)
  pandoc.system.make_directory(target, true)
  local file = assert(io.open(pandoc.path.join({ target, name }), 'w'))
  file:write(standalone(contents))
  file:close()
  return folder .. '/' .. name
end

-- 有 Mermaid 的圖留 Mermaid，其他圖把 SVG 存成檔案
local function figure(fig)
  local out = pandoc.Blocks({})
  local caption = stringify(fig.caption.long)
  local mermaid = false
  pandoc.walk_block(pandoc.Div(fig.content), { CodeBlock = function(c)
    mermaid = mermaid or c.classes:includes('mermaid')
  end })
  for i, b in ipairs(fig.content) do
    local next_block = fig.content[i + 1]
    local summary = (b.t == 'Plain' or b.t == 'Para') and next_block
      and next_block.t == 'CodeBlock' and next_block.classes:includes('mermaid')
    if has_svg(b) then
      if not mermaid then
        pandoc.walk_block(pandoc.Div({ b }), { Image = function(image)
          local path = is_svg(image) and save_svg(image.src, caption)
          if path then out:insert(pandoc.Para({ pandoc.Image(caption, path) })) end
        end })
      end
    elseif not summary then
      out:insert(b)
    end
  end
  if caption ~= '' then out:insert(pandoc.Para({ pandoc.Emph(pandoc.utils.blocks_to_inlines(fig.caption.long)) })) end
  return out
end

-- 只有純行內的 cell 能寫成 pipe table，其餘攤平成一行
local function flatten(blocks)
  local parts = pandoc.List({})
  local function visit(bs)
    for _, b in ipairs(bs) do
      if b.t == 'BulletList' or b.t == 'OrderedList' then
        for _, item in ipairs(b.content) do visit(item) end
      elseif b.t == 'Div' or b.t == 'BlockQuote' then visit(b.content)
      else parts:insert(pandoc.utils.blocks_to_inlines({ b })) end
    end
  end
  visit(blocks)
  local line = pandoc.Inlines({})
  for i, p in ipairs(parts) do
    if i > 1 then line:insert(pandoc.Str('；')) end
    line:extend(p)
  end
  return { pandoc.Plain(line:walk({
    LineBreak = function() return pandoc.Space() end,
    SoftBreak = function() return pandoc.Space() end,
  })) }
end

local function table_(tbl)
  local merged = false
  local function rows(list)
    for _, row in ipairs(list) do
      for _, cell in ipairs(row.cells) do
        cell.contents = flatten(cell.contents)
        merged = merged or cell.col_span > 1 or cell.row_span > 1
      end
    end
  end
  rows(tbl.head.rows)
  for _, body in ipairs(tbl.bodies) do rows(body.head); rows(body.body) end
  rows(tbl.foot.rows)
  -- 欄寬會讓 writer 放棄 pipe table
  tbl.colspecs = tbl.colspecs:map(function(c) return { c[1], nil } end)
  if merged then
    warn('表格含合併儲存格，要手動轉：' .. stringify(pandoc.utils.to_simple_table(tbl).header[1] or {}))
  end
  return tbl
end

-- <section id="trust"> 的 <dl> 轉成 YAML frontmatter
local function frontmatter(div)
  local lines, seen = { '---' }, {}
  div:walk({ DefinitionList = function(dl)
    for _, item in ipairs(dl.content) do
      local key, body = stringify(item[1]), pandoc.Div(item[2][1])
      seen[key] = true
      if key == 'sources' then
        table.insert(lines, 'sources:')
        body:walk({ BulletList = function(list)
          for n, li in ipairs(list.content) do
            local url, id
            pandoc.Div(li):walk({
              Link = function(a) url = url or a.target end,
              Div = function(d) if d.identifier ~= '' then id = id or d.identifier end end,
              Span = function(s) if s.identifier ~= '' then id = id or s.identifier end end,
            })
            if id and url then source_urls[id] = url end
            table.insert(lines, '  - id: ' .. (id and id:gsub('^src%-', '') or 'source-' .. n))
            table.insert(lines, '    title: ' .. quote(stringify(li)))
            table.insert(lines, '    resource: ' .. quote(url or stringify(li)))
          end
        end })
      elseif key == 'verified' then
        local entries = {}
        body:walk({ BulletList = function(list)
          for _, li in ipairs(list.content) do
            local by, at = stringify(li):match('^(.-)%s*@%s*(%d%d%d%d%-%S+)')
            if by then table.insert(entries, '  - { by: ' .. quote(by) .. ', at: ' .. at .. ' }')
            else warn('verified 項目看不懂，未寫入 frontmatter：' .. stringify(li)) end
          end
        end })
        table.insert(lines, #entries > 0 and 'verified:\n' .. table.concat(entries, '\n') or 'verified: []')
      elseif key == 'stale_after' then
        table.insert(lines, 'stale_after: ' .. (stringify(body):match('%d%d%d%d%-%d%d%-%d%d[%dT:Z+-]*') or 'null'))
      else
        warn('信任欄位不認得，未寫入 frontmatter：' .. key)
      end
    end
  end })
  for _, key in ipairs({ 'sources', 'verified', 'stale_after' }) do
    if not seen[key] then warn('缺信任欄位：' .. key) end
  end
  table.insert(lines, '---')
  return table.concat(lines, '\n')
end

function Pandoc(doc)
  local map = anchors(doc)
  doc = doc:walk({
    Div = function(d)
      if d.identifier == 'trust' then trust = frontmatter(d); return {} end
    end,
  })
  doc = doc:walk({
    Figure = figure,
    Table = table_,
    DefinitionList = function(dl)
      local out = pandoc.Blocks({})
      for _, item in ipairs(dl.content) do
        out:insert(pandoc.Para({ pandoc.Strong(item[1]) }))
        for _, def in ipairs(item[2]) do out:extend(def) end
      end
      return out
    end,
    Link = function(a)
      local id = a.target:match('^#(.+)')
      if not id then return nil end
      if source_urls[id] then a.target = source_urls[id]; return a end
      if id == 'trust' then return a.content end
      if map[id] then a.target = '#' .. map[id] else warn('錨點找不到目標：#' .. id) end
      return a
    end,
  })
  doc = doc:walk({ Image = function(i)
    if is_svg(i) then warn('有 SVG 不在 <figure> 內，已移除'); return {} end
  end })
  doc.meta = {}
  if trust then doc.blocks:insert(1, pandoc.RawBlock('markdown', trust)) end
  return doc
end
