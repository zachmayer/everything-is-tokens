-- Pandoc writes a table it can't express as a pipe table (merged cells, paragraphs or lists in a
-- cell) as "[TABLE]". Make every cell one line of text spanning one row and column, so each table
-- is written as a pipe table.

local function flatten(cell)
  cell.row_span = 1
  cell.col_span = 1
  local inlines = pandoc.utils.blocks_to_inlines(cell.contents, { pandoc.Space() })
  inlines = inlines:walk({ LineBreak = function() return pandoc.Space() end })
  cell.contents = { pandoc.Plain(inlines) }
  return cell
end

local function flatten_rows(rows)
  for _, row in ipairs(rows) do
    for i, cell in ipairs(row.cells) do
      row.cells[i] = flatten(cell)
    end
  end
end

function Table(table)
  flatten_rows(table.head.rows)
  for _, body in ipairs(table.bodies) do
    flatten_rows(body.head)
    flatten_rows(body.body)
  end
  flatten_rows(table.foot.rows)
  return table
end
