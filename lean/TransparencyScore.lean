import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic

/-!
# Donation transparency score — formal properties

Formalizes the algebra of the scoring rubric in `docs/rubric.md`:
weighted average over confirmed areas, coverage, bounds, monotonicity.
This verifies properties of the *scoring formula*, not the transparency
of any real organization.
-/

namespace DonationTransparency

/-- Weighted total over areas with weights `w` and scores `s`. -/
def weightedTotal (w s : Fin 6 → ℝ) : ℝ := ∑ i, w i * s i

/-- Coverage: sum of weights of confirmed areas. -/
def coverage (w : Fin 6 → ℝ) : ℝ := ∑ i, w i

/-- Overall score: weighted average (coverage-normalized). -/
noncomputable def overall (w s : Fin 6 → ℝ) : ℝ := weightedTotal w s / coverage w

/-- If every score is in `[0, 100]` and weights are nonnegative with
positive coverage, the overall score is in `[0, 100]`. -/
theorem overall_mem_Icc {w s : Fin 6 → ℝ}
    (hw : ∀ i, 0 ≤ w i) (hcov : 0 < coverage w)
    (hs0 : ∀ i, 0 ≤ s i) (hs100 : ∀ i, s i ≤ 100) :
    overall w s ∈ Set.Icc 0 100 := by
  constructor
  · apply div_nonneg _ hcov.le
    exact Finset.sum_nonneg fun i _ => mul_nonneg (hw i) (hs0 i)
  · rw [overall, div_le_iff₀ hcov]
    calc weightedTotal w s = ∑ i, w i * s i := rfl
      _ ≤ ∑ i, w i * 100 :=
          Finset.sum_le_sum fun i _ =>
            mul_le_mul_of_nonneg_left (hs100 i) (hw i)
      _ = 100 * coverage w := by
          unfold coverage; rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by ring

/-- Monotonicity: improving any area score (weights fixed, nonnegative,
positive coverage) never lowers the overall score. -/
theorem overall_mono {w s t : Fin 6 → ℝ}
    (hw : ∀ i, 0 ≤ w i) (hcov : 0 < coverage w)
    (h : ∀ i, s i ≤ t i) :
    overall w s ≤ overall w t := by
  apply div_le_div_of_nonneg_right _ hcov.le
  exact Finset.sum_le_sum fun i _ =>
    mul_le_mul_of_nonneg_left (h i) (hw i)

/-- Scaling all weights by a positive constant does not change the score
(weight normalization invariance). -/
theorem overall_scale {w s : Fin 6 → ℝ} {c : ℝ} (hc : c ≠ 0) :
    overall (fun i => c * w i) s = overall w s := by
  have h1 : weightedTotal (fun i => c * w i) s = c * weightedTotal w s := by
    simp [weightedTotal, Finset.mul_sum]; apply Finset.sum_congr rfl; intro i _; ring
  have h2 : coverage (fun i => c * w i) = c * coverage w := by
    simp [coverage, Finset.mul_sum]
  unfold overall; rw [h1, h2]; field_simp

/-- The rubric weights sum to 1. -/
theorem rubric_weights_sum :
    (25 + 20 + 15 + 15 + 15 + 10 : ℝ) / 100 = 1 := by norm_num

/-- Program-ratio band score is monotone in the ratio. -/
noncomputable def ratioScore (p : ℝ) : ℝ :=
  if p ≥ 85 then 100 else if p ≥ 80 then 75 else if p ≥ 65 then 50
  else if p ≥ 40 then 25 else 0

theorem ratioScore_mono : Monotone ratioScore := by
  intro a b hab
  unfold ratioScore
  split_ifs <;> simp_all <;> linarith

theorem ratioScore_mem_Icc (p : ℝ) : ratioScore p ∈ Set.Icc 0 100 := by
  unfold ratioScore
  split_ifs <;> constructor <;> norm_num

end DonationTransparency
