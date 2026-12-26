# Decisions in practice / Rozhodování v praxi

[English](EN.md) · [Česky](CS.md) · [Video inventory](coverage.md)

[More cases and source links, pages 163–312](../cases/README.md)

Page 126 connects the earlier supplements with 36 new exercises. On page 2 choose **More chapters** or **Další kapitoly**. The arrows now continue across editions. Earlier footers retain the page count of each edition.

## Try to fool a passing test

From the repository root, run `python zdroje/decisions/read_state.py`. It uses only Python 3 and synthetic data. Look at which implementations pass the repeat check. Then compare what happened to both messages. The exercise on p. 138 explains the difference.

## Sources by page

The links open a relevant passage or a pinned change. The exercises, sample values and proposed safeguards are our adaptations. The Turing Post TV video is commentary. Lauren Tan speaks directly in the Syntax, Matt Pocock and AI Engineer recordings.

| Page | Source | Starting point |
| --- | --- | --- |
| 127 | [Theo 12:29](https://youtu.be/4I3xRJ5xwtA?t=749) | A finance expert who uses the app daily. Ask for two transactions that look alike but should count differently. |
| 128 | [Theo 19:58](https://youtu.be/5KvY8CnBB3w?t=1198) | Partial understanding of a codebase. Test an explanation with a prediction about a second read. |
| 129 | [Theo 10:41](https://youtu.be/vndWIXZtD1A?t=641) | Selecting numbered findings and rechecking them after other changes land. |
| 130 | [Theo 19:30](https://youtu.be/vndWIXZtD1A?t=1170) | Labelling a batch and setting a transfer target. The four measurements here are invented. |
| 131 | [Theo 29:53](https://youtu.be/vndWIXZtD1A?t=1793) | Reviewing uncertain recommendations before changing the criteria. Measure false closures on unseen examples. |
| 132 | [Theo 28:03](https://youtu.be/GtJKFhztgdM?t=1683) | A backend that only one teammate could change. Test the next person's independence. |
| 133 | [Tan / Syntax 4:45](https://youtu.be/oUxt3qG3QvE?t=285) | Use types and checks to retain decisions between sessions. |
| 134 | [Tan / AI Engineer 6:10](https://youtu.be/O_zcc6Xl12g?t=370) | Directory conventions and dependency checks across process boundaries. |
| 135 | [Tan / Matt Pocock 20:51](https://youtu.be/MN9dGgmLyso?t=1251) | Moving repeatable verification from regenerated scripts into a reusable command. See also 22:56. |
| 136 | [Tan / Syntax 7:36](https://youtu.be/oUxt3qG3QvE?t=456) | Outdated advice can steer later sessions. Check the original case after editing it. |
| 137 | [Tan / Matt Pocock 44:05](https://youtu.be/MN9dGgmLyso?t=2645) | Group reports with shared symptoms. At 47:35, collect repeated patterns before fixing them. |
| 138 | [Turing Post TV 9:53](https://youtu.be/MZBOhIZ14TU?t=593) | A technical explainer about Tan's ideas. Weak specifications can admit useless solutions. The message exercise is original. |
| 139 | [Theo 17:32](https://youtu.be/ebILGCoN4UU?t=1052) | The model, its surrounding software and its tools play different roles. |
| 140 | [T3 Code / Review](https://github.com/pingdotgg/t3code/commit/57313e34df5162db06a2ecc3b2ab45218aec39ab) | Julius Marminge's review change checks client and agent paths. Test a reverse action on another device. |
| 141 | [T3 Code / Replay](https://github.com/pingdotgg/t3code/blob/953b6a3a5c7dfa2d9c06e9247273490c28fbfaca/.agents/skills/test-t3-app/SKILL.md) | T3's development replay simulates a streamed response. A live provider is a separate check. |
| 142 | [T3 Code / Browser](https://github.com/pingdotgg/t3code/commit/1a3f76e80afd33785d06c2acaf0e80eb1785c1e6) | Yash-Singh1 changed the recovery instructions when a browser status has no usable tab. |
| 143 | [T3 Code / Triage](https://github.com/pingdotgg/t3code/commit/1e25ef9e5747c321af91b81ab3492b22c65a91da) | maria-rcks distinguishes an automated notice from maintainer participation. |
| 144 | [T3 Code / Workflows](https://github.com/pingdotgg/t3code/blob/953b6a3a5c7dfa2d9c06e9247273490c28fbfaca/skills/t3-workflows/SKILL.md) | Durable execution, stable step names and external effects after a restart. Read the replay rules. |
| 145 | [Theo 22:08](https://youtu.be/8WbW_n95wc4?t=1328) | Breaking down a long-running branch into changes that can land earlier. |
| 146 | [Theo 5:58](https://youtu.be/fpjDwg-1ATA?t=358) | Ranking network traffic before splitting work. See 6:52 and 7:40 on separate measurement and review. |
| 147 | [Theo 43:53](https://youtu.be/YYw-xiP1His?t=2633) | A December livestream on storage measurements. Try both reading a conversation and resuming unfinished work. |
| 148 | [Theo 17:08](https://youtu.be/TFCDWrEBaFM?t=1028) | Review instructions by area and a separate check that reviewers follow them. |
| 149 | [Theo 35:56](https://youtu.be/vndWIXZtD1A?t=2156) | Trimming context after successful evaluations. Also see 34:29 on reproducing the original failure. |
| 150 | [Theo 16:40](https://youtu.be/5Bmp9cz1JN8?t=1000) | The verification and merge stages of a skill. Compare the explicit handoff in the second source below. |
| 151 | [Theo 15:19](https://youtu.be/XR8DKGE-fMM?t=919) | Weigh benefit and shipping risk across related changes. |
| 152 | [Theo 37:16](https://youtu.be/r_dw-1109Ag?t=2236) | Steering what a summary retains. Test the next action after handing over pending work. |
| 153 | [Theo 7:16](https://youtu.be/Xdxp3lbQKyQ?t=436) | When delegation breaks, distinguish direct inspection from independent review. |
| 154 | [Tan / Syntax 15:34](https://youtu.be/oUxt3qG3QvE?t=934) | Restrict expensive work in frequently called code. Compare the repeated timers in Tan's talk. |
| 155 | [Tan / AI Engineer 11:35](https://youtu.be/O_zcc6Xl12g?t=695) | Testing UI properties across sequences. The note example uses an original scenario. |
| 156 | [Theo 42:20](https://youtu.be/hiI0Vk4NgeY?t=2540) | Recovery after integration. The backward compatibility drill is an original example. |
| 157 | [Theo 19:53](https://youtu.be/q1D90-uGvBg?t=1193) | What a skill menu discovers and what the runtime invokes. Compare the probe at 33:13. |
| 158 | [Theo 28:07](https://youtu.be/xq0eB8vxeqk?t=1687) | Evaluate tool descriptions on missed cases. Compare the smaller description after 29:14. |
| 159 | [Theo 13:23](https://youtu.be/oPZLPUtmROo?t=803) | Running logic outside a mobile UI. Use the same implementation and retest on the device. |
| 160 | [Theo 5:46](https://youtu.be/FsDUOUV9Vs8?t=346) | A disappearing thread after refresh. Control the timing of the reply. |
| 161 | [Theo 14:48](https://youtu.be/vu8X3YroB-w?t=888) | A blind review of early results. Distinguish the first draft from the reviewed patch. |
| 162 | [Theo 19:24](https://youtu.be/5Bmp9cz1JN8?t=1164) | Using an early release channel to catch regressions before wider distribution. |

For page 150 compare [stopping before merge](https://youtu.be/TWoS5Nmyoc8?t=558) with [continuing through merge](https://youtu.be/5Bmp9cz1JN8?t=1000). For page 154 compare [Tan's timer example](https://youtu.be/O_zcc6Xl12g?t=453). For pages 140 and 143 see the project instructions for [client parity](https://github.com/pingdotgg/t3code/blob/953b6a3a5c7dfa2d9c06e9247273490c28fbfaca/AGENTS.md#L55-L66) and [contribution triage](https://github.com/pingdotgg/t3code/blob/953b6a3a5c7dfa2d9c06e9247273490c28fbfaca/.agents/skills/contribution-triage/SKILL.md#L39-L67).

## Rebuild

Use Python 3.12 and PyMuPDF 1.26.6. Run from the repository root in a POSIX shell with the base commit below available. The builder uses the 125-page base, the embedded fonts and both language files in this directory and in `../cases`. The two README source tables supply the footer links. The case study chapter ranges supply the bookmarks and the second index. Use a full clone or fetch the base revision if it is missing from a shallow checkout.

```sh
base=$(mktemp -d)
for lang in EN CS; do
  file=output/pdf/Agentic-Software-Engineering-$lang.pdf
  git show "6bc9b28734d6101ad1bcaf17cec77ed6f132898a:$file" > "$base/$lang.pdf"
  python zdroje/decisions/build.py "$base/$lang.pdf" "zdroje/decisions/$lang.md" "$file"
done
```

Check the cover, the indexes on pages 2, 126 and 163, the arrows and bookmarks, and the links on pages 127–162 and 164–312 in both languages.
