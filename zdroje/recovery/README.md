# Recovery and control / Oprava postupu a kontrola

[English source](EN.md) · [Český zdrojový text](CS.md)

| Page | Video passage | What to try |
| --- | --- | --- |
| 122 | [Trying a different model when work runs in circles, 28:53–29:07](https://youtu.be/B8VvqTBBnYE?t=1733); [bounds on reviewer advice, 6:40–7:21](https://youtu.be/B8VvqTBBnYE?t=400) | Hand over the observed failure without the first model's diagnosis. Keep or drop the proposed fix based on one new test. |
| 123 | [Runtime, tools and context, 9:53–10:33](https://youtu.be/2cVnzx6ztJo?t=593) | Probe a single missing capability in the client and directly in its supported runtime. No provider policy or pricing claim is inferred. |
| 124 | [Voice request for bulk project cleanup, 14:21–15:08](https://youtu.be/UJMrCTgJi0I?t=861) | Turn the demo request into an ID-based preview and verify what stays unchanged. The safeguards are guide recommendations, not features claimed by the video. |
| 125 | [Computer-use demonstration, 18:21–19:11](https://youtu.be/UJMrCTgJi0I?t=1101) | Recreate the workflow with mock data on a clean screen before sharing it. |

This pass adds selected, previously unused passages from three existing caption exports. It does not change the count of exports or assert full four-month coverage. See the [earlier scope notes](../agent-operations/README.md#coverage) and [topic index](../replay-lab/README.md). Historical model rankings, vendor-limit speculation, and examples already covered elsewhere are not repeated.

## Rebuild

With PyMuPDF 1.26.6, from the repository root:

```sh
base=$(mktemp -d)
for lang in EN CS; do
  file=output/pdf/Agentic-Software-Engineering-$lang.pdf
  git show "4643301f2f02e2f82af74a2ffa1ee58e45a8a271:$file" > "$base/$lang.pdf"
  python zdroje/field-notes/append.py "$base/$lang.pdf" "zdroje/recovery/$lang.md" "$file"
done
```

Open the new bookmark and check pages 122–125 in both languages.
