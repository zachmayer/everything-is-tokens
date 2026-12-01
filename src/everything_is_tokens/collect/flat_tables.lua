-- Pandoc writes a table it can't express as a pipe table (merged cells, paragraphs or lists in a
-- cell) as "[TABLE]". Lay every row out on the table's grid, an empty cell wherever a merged cell
-- covered one, and make every cell one line of text, so each table is written as a pipe table with
-- every value under its own header.

local function flatten(cell)
  local inlines = pandoc.utils.blocks_to_inlines(cell.contents, { pandoc.Space() })
  inlines = inlines:walk({ LineBreak = function() return pandoc.Space() end })
  cell.contents = { pandoc.Plain(inlines) }
  cell.row_span = 1
  cell.col_span = 1
  return cell
end

local function grid(rows)
  local covered = {} -- column: how many more rows a cell above still covers
  for _, row in ipairs(rows) do
    local cells, column, next_cell = {}, 1, 1
    while next_cell <= #row.cells or (covered[column] or 0) > 0 do
      if (covered[column] or 0) > 0 then
        covered[column] = covered[column] - 1
        table.insert(cells, pandoc.Cell({}))
        column = column + 1
      else
        local cell = row.cells[next_cell]
        next_cell = next_cell + 1
        local width, height = cell.col_span, cell.row_span
        table.insert(cells, flatten(cell))
        for spanned = column, column + width - 1 do
          if height > 1 then covered[spanned] = height - 1 end
          if spanned > column then table.insert(cells, pandoc.Cell({})) end
        end
        column = column + width
      end
    end
    row.cells = cells
  end
end

function Table(table)
  grid(table.head.rows)
  for _, body in ipairs(table.bodies) do
    grid(body.head)
    grid(body.body)
  end
  grid(table.foot.rows)
  return table
end
