# Wireframes Format

What each view looks like once the change is built, so the user can judge the layout before any code exists and the builder does not have to guess it.

## When A Design Has Them

- The change adds, removes, moves or relabels something on a screen: draw every view it touches.
- It only rewords text, or changes no screen: leave them out.

## Files

A folder, `2-design/wireframes/`, linked from the design and the spec's index:

- `1-index.md` - the pictures in the order a user meets the views, each embedded under an h2 naming the view.
- One SVG per view, numbered after the index: `2-album-grid.svg`, `3-side-by-side.svg`. A pane, dialog or menu that opens over a view gets its own, drawn over that view.

The index opens with what the pictures fix and what they leave open: they show the layout, the labels and the order of the controls, and the text wins where the two differ. Sizes, spacing and exact colours are the builder's. Then a legend, one bullet per style of control. Under each h2, one or two sentences say which state is shown, then the picture:

```markdown
## Side By Side

A group of eight with three culled, which leaves five in view. The first is picked and has the focus.

![Side by side, with Plan, Act and Undo](3-side-by-side.svg)
```

## What A Picture Shows

- The whole window at a realistic size, not the changed part alone, so that crowding shows.
- Every control in its place, with the exact label the design gives it, its count and its shortcut key included.
- One busy, realistic state: something selected, something marked, one control disabled. An empty screen hides the problems.
- Made-up names and content, never the user's own. A photo or other image is a box with a cross.
- The app's own background, text and accent colours, taken from its stylesheet, so that a warning or a main action reads as one.
- Each kind of control in one style throughout, matching the legend.

## Drawing Them

- Plain SVG with real text elements, so that a label can be searched and a change shows in a diff. No scripts, web fonts or linked images.
- For more than one view, generate them all from one throwaway script outside the repo, so that a shared control looks and reads the same in each.
- Render each in a browser and look at it before the design review. Fix overlapping or cut-off text, and compare every label with the design's text.
- When a later decision changes a label or a control, change the picture in the same commit as the text.
