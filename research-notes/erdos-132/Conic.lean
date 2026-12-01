import Mathlib.NumberTheory.Divisors
import Mathlib.Tactic

namespace Erdos132Conic

/-- Ordered factors from the difference of the two completed squares. -/
def factors (D A B : ℤ) (p : ℤ × ℤ) : ℤ × ℤ :=
  (2 * D * p.1 + A - 2 * D * p.2 + B, 2 * D * p.1 + A + 2 * D * p.2 - B)

theorem factor_identity (D A B C x y : ℤ)
    (h : D * (x ^ 2 - y ^ 2) + A * x + B * y + C = 0) :
    (2 * D * x + A - 2 * D * y + B) * (2 * D * x + A + 2 * D * y - B) =
      A ^ 2 - B ^ 2 - 4 * D * C := by
  linear_combination 4 * D * h

theorem factors_injective (D A B : ℤ) (hD : D ≠ 0) :
    Function.Injective (factors D A B) := by
  rintro ⟨x, y⟩ ⟨u, v⟩ h
  have h₁ := congrArg Prod.fst h
  have h₂ := congrArg Prod.snd h
  simp only [factors] at h₁ h₂
  have hx : (4 * D) * (x - u) = 0 := by linear_combination h₁ + h₂
  have hy : (4 * D) * (y - v) = 0 := by linear_combination h₂ - h₁
  have hn : (4 : ℤ) * D ≠ 0 := mul_ne_zero (by decide) hD
  exact Prod.ext (sub_eq_zero.mp <| (mul_eq_zero.mp hx).resolve_left hn)
    (sub_eq_zero.mp <| (mul_eq_zero.mp hy).resolve_left hn)

/-- Any finite collection of solutions of a nondegenerate conic has at most
twice the number of positive divisors of the absolute discriminant. -/
theorem card_le_twice_divisors (D A B C : ℤ) (hD : D ≠ 0)
    (hK : A ^ 2 - B ^ 2 - 4 * D * C ≠ 0) (S : Finset (ℤ × ℤ))
    (hS : ∀ p ∈ S, D * (p.1 ^ 2 - p.2 ^ 2) + A * p.1 + B * p.2 + C = 0) :
    S.card ≤ 2 * (A ^ 2 - B ^ 2 - 4 * D * C).natAbs.divisors.card := by
  let K := A ^ 2 - B ^ 2 - 4 * D * C
  let F := factors D A B
  have prod_eq (p) (hp : p ∈ S) : (F p).1 * (F p).2 = K :=
    factor_identity D A B C p.1 p.2 (hS p hp)
  let code (p : ℤ × ℤ) := (decide (0 ≤ (F p).1), (F p).1.natAbs)
  let T := (Finset.univ : Finset Bool) ×ˢ K.natAbs.divisors
  have bound : S.card ≤ T.card := by
    apply Finset.card_le_card_of_injOn code
    · intro p hp
      refine Finset.mem_product.mpr ⟨Finset.mem_univ _, Nat.mem_divisors.mpr ⟨?_, ?_⟩⟩
      · exact Int.natAbs_dvd_natAbs.mpr ⟨(F p).2, (prod_eq p hp).symm⟩
      · exact Int.natAbs_ne_zero.mpr hK
    · intro p hp q hq he
      have hs := congrArg Prod.fst he
      have ha := congrArg Prod.snd he
      change decide (0 ≤ (F p).1) = decide (0 ≤ (F q).1) at hs
      change (F p).1.natAbs = (F q).1.natAbs at ha
      have hf : (F p).1 = (F q).1 := by
        rcases Int.natAbs_eq_natAbs_iff.mp ha with heq | heq
        · exact heq
        · by_cases h : 0 ≤ (F p).1 <;> simp [h] at hs <;> omega
      have hn : (F q).1 ≠ 0 := by
        intro hzero
        have h := prod_eq q hq
        rw [hzero, zero_mul] at h
        exact hK h.symm
      apply factors_injective D A B hD
      apply Prod.ext hf
      apply mul_left_cancel₀ hn
      rw [← hf, prod_eq p hp, hf, prod_eq q hq]
  simpa [T, K] using bound

#print axioms factor_identity
#print axioms factors_injective
#print axioms card_le_twice_divisors

end Erdos132Conic
