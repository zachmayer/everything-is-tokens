---
url: https://github.com/golang/go/commit/5e9534e62225b2f58f3b4b3d410e63f29f6566f5
published: 2026-11-25T04:56:03Z
source: github:golang/go
---

# golang/go:src/cmd/compile/internal/dwarfgen/dwinl.go

```
	// Only after including descendants' ranges can we tell whether a body
	// really has no executable code. Discovery in imap alone is insufficient:
	// positions on zero-width instructions can discover a range-less inline.
	// Give such bodies the range of their retained call-site instruction.
	// Leave surviving bodies' ranges alone.
	empty := make([]bool, len(inlcalls.Calls))
	for i, c := range inlcalls.Calls {
		empty[i] = len(c.Ranges) == 0
	}
	addedAnchor := false
	for _, mark := range fnsym.Func().InlMarks {
		idx := imap[int(mark.Index())]
		if !empty[idx] {
			continue
		}
		p := mark.Prog()
		end := fnsym.Size
		for q := p.Link; q != nil; q = q.Link {
			if q.Pc > p.Pc {
				end = q.Pc
				break
			}
		}
		if end > p.Pc {
			inlcalls.Calls[idx].Ranges = append(inlcalls.Calls[idx].Ranges,
				dwarf.Range{Start: p.Pc, End: end})
			addedAnchor = true
		}
	}
	if addedAnchor {
		for i := range inlcalls.Calls {
			ranges := inlcalls.Calls[i].Ranges
			slices.SortFunc(ranges, func(a, b dwarf.Range) int {
				return cmp.Compare(a.Start, b.Start)
			})
			inlcalls.Calls[i].Ranges = dwarf.MergeRanges(ranges, nil)
		}
		for k, c := range inlcalls.Calls {
			if c.Root {
				unifyCallRanges(inlcalls, k)
			}
		}
	}
```
