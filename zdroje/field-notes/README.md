# Building the field notes

The original 81 pages are the published Revision 5 PDFs. Edit `EN.md` and `CS.md` in parallel. Each second-level heading starts one new page. Subheads and the closing blockquote follow the layout on page 72.

From the repository root, with Python and PyMuPDF installed, run the following in a POSIX shell. Use a fresh temporary directory for the two original PDFs. The renderer uses the fonts embedded in each original. It stops rather than emitting a missing glyph or spilling into the footer.

```sh
base=$(mktemp -d)
for lang in EN CS; do
  file=output/pdf/Agentic-Software-Engineering-$lang.pdf
  git show "b1c203da930c37549ba442672422e44495b3924f:$file" > "$base/$lang.pdf"
  python zdroje/field-notes/append.py "$base/$lang.pdf" "zdroje/field-notes/$lang.md" "$file"
done
```

Open the new bookmark and follow the arrows. The original pages, source links, form fields and bookmarks stay in place. The older page counters refer to the 81-page published edition.
