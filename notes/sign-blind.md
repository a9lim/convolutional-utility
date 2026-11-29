# Sign-blind agents: feeling only the size of utility

**Status: exploring (2026-11-29); a9's question, not the post.** Two loosely named agents
with agent sign `s`: a "Nietzschean" (`s = +1`) whose felt utility is `|·|`, every experience
affirmed by its intensity, and a "Buddhist" (`s = −1`) whose felt utility is `−|·|`, every
experience suffering. How they behave in the canonical model, with and without biphasic
memory (`adaptation.md`: afterglow `m μ^j` minus adaptation `c γ^j`, mass `h`). Additive
reading, foreseen lives, no news unless stated. Life calibration (a week: `A = 0.149`,
`B = 0.171`, so `A + B = 0.321`); biphasic at `h = ½` with a year's reach. Checks:
`sign-blind.py` (`python notes/sign-blind.py`). No literature pass yet; not reviewed by a
second agent.

## Where the absolute value sits

- **Base:** `e = s|u| + Ke`, echoes linear. The canonical model run on base utility `s|u|`,
  so every result in core, `adaptation.md` and `death.md` carries over with that
  substitution. In X3's terms the Nietzschean is a base kink of slope −1 on losses, and the
  Buddhist the same kink on gains. *standard, given the substitution*
- **Whole moment:** `e = s|u + Ke + N|`. The felt total is sign-blind: memories,
  anticipation and the comedown are felt by size alone. A kink after the sum, outside X1–X4,
  which kink each channel's input. Closer to amor fati, and where recursion has content.
  *synthesis*
- **A dial between.** `(1−θ)x + θs|x|` is `x` on one side of zero and `(1−2θ)x` on the
  other: a kink of slope `1 − 2θ` on losses (Nietzschean) or on gains (Buddhist). `θ = 0` is
  the ordinary agent, `θ = ½` an agent blind to losses (or gains), `θ = 1` the sign-blind
  agents here. Only the endpoints are worked out. *standard algebra*

## Base placement

- **Exact antagonists.** `e_B = −e_N` on every path, so the Buddhist ranks every pair of lives
  in reverse. [checked]
- **No valence preference.** A joy and an equal suffering are one event. The Nietzschean is
  risk-seeking (convex in `u`) and values mean-zero noise for itself; the Buddhist avoids
  pure gains. A base kink moves levels and prices no information (X3), so with linear news
  information stays neutral for both.
- **Without biphasic memory** (nonnegative kernels, positive life weights).
  - The Nietzschean's base utility is never negative, so an extension never hurts
    (`death.md`, chosen dates). After 100 intense weeks and then calm, it lives through the
    afterglow and is indifferent after that: W = 145.8 dying at week 100, 146.2 from about
    week 200 on. *numerical*
  - The Buddhist's life-sum `−wᵀ|u|` is negative for any life that feels anything: it prefers
    never to have been born, and dies the week intensity ends. The momentary self agrees
    (exit rule `S = −0.014` at week 99). *numerical*
  - Formally an exit-seeker, which is where the label fails: craving non-existence
    (vibhava-taṇhā) is one of the three cravings the tradition says to give up.
    *speculation, as a reading*
- **With biphasic memory** (`h = ½`). Contrast lets the felt state take the sign base utility
  cannot.
  - **Withdrawal.** After 100 intense weeks the Nietzschean's calm feels negative from the
    first week (lowest −0.52). The planner's best death date is the week intensity ends
    (W = 101.9 there, 84.2 at week 695), and the momentary self agrees (`S = −0.067` at week
    99, against `+0.014` without adaptation). This is `death.md`'s "positive levels become
    intolerable after a relative drop", with intensity as the level: "die at the right
    time", nearly literally. *numerical; the reading speculation*
  - **Escalation.** Adaptation adds `h/(1−γ)` to `M₁` (`adaptation.md`), so rising lives win:
    a 600-week intensity ramp from 0 to 2 scores 543.6 rising and 509.5 falling (882.4 and
    881.4 without adaptation). *numerical*
  - **Relief.** The Buddhist's calm after suffering feels positive, so it wants the longest
    calm epilogue it can get (−101.9 dying at week 100, −84.2 at 695): adaptation moves a
    moment's weight from 1.20 at death toward 0.85 in the interior. It prefers
    de-escalation. *numerical*
  - **Still antinatal.** Life weights stay positive at every length checked (lowest 0.71, at
    birth), so relief never repays the suffering in full. [checked, lengths 1–1200] Under
    pure adaptation the weight one period before death is `1 − h(1−γ)`, negative only when
    the lag-1 adaptation weight exceeds one. *derived*

## Whole-moment placement

- **Mirrors, not antagonists.** `e_B(u) = −e_N(−u)`: the Buddhist is the Nietzschean in a
  world with pleasure and pain swapped, felt with the opposite sign. [checked]
- **Well-founded at the calibration.** The map `e ↦ s|u + Ke|` has Lipschitz constant
  `Σ|k|` (0.755 at `h = ½`), a contraction, so there is one felt path. [checked: plain
  iteration from two starts]
- **Valence comes back, and the two agents agree on it.**
  - Sustained `u = c` of sign `σ`, on ℤ: `x = c + Me`, `e = s|x|`, so `|e| = |c|/(1 − sσM)`,
    with `M = A + B − h` the net echo mass. [derived; checked mid-life]
  - The Nietzschean maximizes `|e|` and the Buddhist minimizes it, so both prefer sustained
    outcomes with `σ = sign M`, at intensity ratio `(1+|M|)/(1−|M|)`. [checked on a grid of
    `h` from 0 to 0.9]
  - Reading: an agent's echoes carry its felt sign times the sign of `M`, and act as a
    reference that base utility adds to or cancels. The Nietzschean wants to add to it, the
    Buddhist to cancel it.

    | | `M` | Nietzschean: pleasure / pain | Buddhist: pleasure / pain |
    |---|---|---|---|
    | no adaptation | +0.32 | 1.47 / 0.76 | −0.76 / −1.47 |
    | `h = A + B` | 0 | 1 / 1 | −1 / −1 |
    | `h = ½` | −0.18 | 0.85 / 1.22 | −1.22 / −0.85 |

  - Without adaptation both prefer pleasure: warm memories cushion the Nietzschean's pain,
    and pleasure cancels the Buddhist's remembered suffering. Once adaptation outweighs echo
    inflation (`h > A + B`, `adaptation.md`'s cancellation point), both prefer sustained
    pain: a high bar makes pain feel more intense, and mild pain cancels the Buddhist's
    relief. *synthesis*
  - Shape: on the 0-to-2 ramp at `h = ½`, both rank like an ordinary adapting agent, rising
    pleasure (Nietzschean 543.6 against 510.6; Buddhist −664.7 against −721.4) and falling
    pain (721.4 against 664.7; −510.6 against −543.6). One example, no theorem.
    *numerical*
  - Engineered equanimity: a Buddhist that controls `u` reaches `e = 0` from any past by
    setting `u_t = −(Ke)_t`, cancelling its own memory: pleasure against remembered suffering
    without adaptation, pain against relief once adaptation dominates. *derived; unchecked*
- **Isolated events** are nearly sign-symmetric: the echoes around one event are small, and
  its own echo comes after it. A ±5 event in a neutral 1200-week life gives the Nietzschean
  7.36 / 7.12. Adaptation raises this to 10.92 / 10.64, the comedown felt as intensity; under
  the base placement adaptation cuts the same event to 4.24. *numerical*
- **Exits** (planner, foreseen; 100 intense weeks, then calm). Biphasic memory no longer
  rescues the Buddhist, since relief is suffering too: it dies at the first chance with or
  without adaptation, and living on costs more with it (after pleasure: −95.4 at week 100,
  −122.3 at 695). The Nietzschean wants more life (101.9 → 127.7 with adaptation; without,
  indifferent once the afterglow passes). No monotonicity result: an appended moment enters
  earlier selves' anticipation, which can cancel an earlier moment's intensity. *numerical*
- **Stricter well-foundedness.** In the flipped regime (`sσ = −1`: the Nietzschean in pain,
  the Buddhist in pleasure) the effective kernel is `−K`, so adaptation acts as positive
  memory of mass `h − A − B`.
  - Necessary: `|M| < 1`, so `h < 1 + A + B` (1.32 here; 1.17 with memory only), against the
    linear agent's `h < (1+γ)/(1−γ) ≈ 103` (`adaptation.md`). Sufficient: `Σ|k| < 1`. The
    sharp condition between them is open. [derived; checked with memory only]
  - Past the threshold, a runaway: falling short of a high bar is itself intensity, which
    raises the bar. Memory only, sustained pain: bounded at `h = 1.1` (13.6 at week 3000,
    steady state 14.0), 647 at `h = 1.25`, 4 × 10⁷ at 1.5. Under sustained pleasure at
    `h = 1.5` the calm state is locally stable, and one shock tips it: 100 recovers, 150 runs
    away. *numerical*
  - With anticipation the approach is slow: mid-life of a 2400-week life at `h = 1.25`, 10.2
    against a steady state of 14.1. *numerical*

## Open

- **News.** Under the whole placement `|·|` is convex, so to first order mean-zero surprises
  raise the Nietzschean's felt state and lower the Buddhist's. The Nietzschean should then
  want fine affect filtrations and the Buddhist coarse ones (D7). The news loop is not run.
- The dial `θ`: where the valence flip and the runaway threshold sit for partial agents.
- Momentary selves under the whole placement (only the planner is computed).
- A sign-blind critic among the learners (`experiments/learned_expectations/`).
