import HlavniMestoPraha
/-!
# Věty o složení orgánů a o rozdělení rozhodování

Každá věta platí pro všechny vstupy. Protipříklady jsou konkrétní čísla, na kterých je vidět nález.
-/
namespace Praha.Vety
open Praha.Organy Praha.Rozhodovani

/-- Kde se rada volí, tam jde vždy složit: pět členů vyhoví každému zastupitelstvu s aspoň 15 členy. -/
theorem rada_jde_slozit (n : Nat) (h : radaSeVoli n) : radaMCPlatna n 5 := by
  unfold radaMCPlatna; unfold radaSeVoli at *; omega

/-- Devítičlennou radu může mít jen zastupitelstvo s aspoň 27 členy. -/
theorem devet_radnich (n : Nat) : radaMCPlatna n 9 ↔ 27 ≤ n := by
  unfold radaMCPlatna radaSeVoli; omega

/-- Městská část do 10 000 obyvatel, která počet zastupitelů neurčí včas, radu nevolí. -/
theorem bez_urceni_bez_rady (ob : Nat) (h : ob ≤ 10000) : ¬ radaSeVoli (pocetZMCBezUrceni ob) := by
  unfold radaSeVoli pocetZMCBezUrceni rozpetiZMC
  repeat' split
  all_goals simp
  all_goals omega

/-- Nad 10 000 obyvatel se rada volí při každém přípustném počtu zastupitelů. -/
theorem nad_deset_tisic_rada (ob n : Nat) (h : 10000 < ob) (hn : pocetZMCPlatny ob n) : radaSeVoli n := by
  unfold pocetZMCPlatny rozpetiZMC at hn
  unfold radaSeVoli
  repeat' split at hn
  all_goals simp at hn
  all_goals omega

/-- Dvě usnesení přijatá většinou všech členů mají společného hlasujícího: protichůdná usnesení neprojdou zároveň. -/
theorem vetsiny_se_protinaji (n a b : Nat) (ha : prijato n a) (hb : prijato n b) : n < a + b := by
  unfold prijato at *; omega

/-- Třetina všech členů je počet zaokrouhlený nahoru. -/
theorem tretina_nahoru (n k : Nat) : tretina n k ↔ (n + 2) / 3 ≤ k := by
  unfold tretina; omega

/-- Rada hlavního města Prahy, která své funkce vykonává, se dokáže usnést, shodnou-li se všichni její členové. -/
theorem rada_hmp_se_usnese (a : Nat) (h : radaHMPVykonava a) : prijato pocetRadyHMP a := by
  unfold radaHMPVykonava at h; unfold prijato pocetRadyHMP; omega

/-- Totéž platí pro radu městské části s lichým stanoveným počtem členů. -/
theorem rada_mc_licha (s a : Nat) (hs : s % 2 = 1) (h : radaMCVykonava s a) : prijato s a := by
  unfold radaMCVykonava at h; unfold prijato; omega

/-- Nález N1: rada se sudým stanoveným počtem a právě polovinou členů své funkce vykonává,
ale usnést se nemůže, ani kdyby se všichni shodli. -/
theorem rada_mc_suda (s : Nat) (hs : s % 2 = 0) : radaMCVykonava s (s / 2) ∧ ¬ prijato s (s / 2) := by
  unfold radaMCVykonava prijato; omega

/-- N1 obecně: rada, která vykonává funkce, se vždy dokáže usnést, právě když je stanovený počet lichý. -/
theorem n1_prave_suda (s : Nat) : (∀ a, radaMCVykonava s a → prijato s a) ↔ s % 2 = 1 := by
  constructor
  · intro h
    have := h (s / 2 + s % 2)
    unfold radaMCVykonava prijato at this; omega
  · intro hs a h; exact rada_mc_licha s a hs h

/-- N1 na číslech: šestičlenná rada je při 18 zastupitelích přípustná, se třemi členy trvá a neusnese se. -/
theorem n1_priklad : radaMCPlatna 18 6 ∧ radaMCVykonava 6 3 ∧ ¬ prijato 6 3 := by decide

/-- Nález N2: majetková účast za přesně 25 000 000 Kč není vyhrazena zastupitelstvu ani radě. Jiná částka zbytková není. -/
theorem n2_ucast (h : Nat) : hmp .ucast h = .zbytkova ↔ h = kc 25000000 := by
  simp only [hmp, kc, Nat.reduceMul]
  by_cases h1 : 2500000000 < h
  · simp [h1] <;> omega
  · by_cases h2 : h < 2500000000
    · simp [h1, h2] <;> omega
    · simp [h1, h2] <;> omega

/-- U ostatních jednání s hranicí pro zastupitelstvo i radu žádná částka nezbývá. -/
theorem pary_bez_mezery (j : Jednani) (h : Nat) (h1 : j ≠ .ucast) (h2 : j ≠ .dar) : hmp j h ≠ .zbytkova := by
  cases j <;> simp_all [hmp, doVcetne] <;> split <;> simp

theorem doVcetne_zast (a h : Nat) : doVcetne a h = .zastupitelstvo ↔ a < h := by
  unfold doVcetne; by_cases x : a < h <;> simp [x]

theorem nadHranici_zast (a h : Nat) : nadHranici a h = .zastupitelstvo ↔ a < h := by
  unfold nadHranici; by_cases x : a < h <;> simp [x]

theorem ucast_zast (h : Nat) : hmp .ucast h = .zastupitelstvo ↔ kc 25000000 < h := by
  simp only [hmp]
  by_cases x : kc 25000000 < h
  · simp [x]
  · by_cases y : h < kc 25000000 <;> simp [x, y]

/-- Co je vyhrazeno zastupitelstvu, zůstane mu vyhrazeno i při vyšší částce. -/
theorem vyssi_castka_zustava (j : Jednani) (h h' : Nat) (hh : h ≤ h') (hz : hmp j h = .zastupitelstvo) :
    hmp j h' = .zastupitelstvo := by
  cases j
  case ucast => rw [ucast_zast] at hz ⊢; omega
  all_goals (simp only [hmp, doVcetne_zast, nadHranici_zast] at hz ⊢; omega)

/-- Rada městské části nemá u těchto jednání nic vyhrazeno. -/
theorem mc_rada_nevyhrazeno (j : Jednani) (h : Nat) : mc j h ≠ .rada := by
  cases j <;> simp [mc, nadHranici] <;> split <;> simp

/-- Hranice městské části nejsou nikde vyšší: co je vyhrazeno zastupitelstvu hlavního města,
je ve stejné výši vyhrazeno i zastupitelstvu městské části. -/
theorem mc_prisnejsi (j : Jednani) (h : Nat) (hz : hmp j h = .zastupitelstvo) : mc j h = .zastupitelstvo := by
  cases j
  case ucast => rfl
  all_goals first | rfl | (simp only [hmp, mc, doVcetne_zast, nadHranici_zast, kc] at hz ⊢; omega)

end Praha.Vety
