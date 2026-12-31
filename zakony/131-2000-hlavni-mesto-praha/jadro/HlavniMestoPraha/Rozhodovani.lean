/-!
# Kdo rozhoduje o majetkovém jednání

Zákon č. 131/2000 Sb., ve znění od 1. 1. 2027: § 59 odst. 3 a § 68 odst. 2 a 3 pro hlavní město Prahu,
§ 89 odst. 2 a § 94 odst. 3 pro městskou část.

Částky jsou v haléřích, aby se hranice daly zkoušet o haléř nad i pod. Model zná jen jednání,
u kterých zákon uvádí částku. Výjimky popsané slovy (dotace ze státního rozpočtu, krizový stav,
sociální výpomoc, ručení ze smlouvy o spolupráci) jsou vstup: model se ptá až na jednání, na které výjimka nedopadá.

U městské části platí § 89 odst. 2 jen pro jednání, která jí svěřuje zákon nebo Statut. Statut model nezná.
-/
namespace Praha.Rozhodovani

/-- Komu zákon rozhodnutí přiděluje. `zbytkova` je § 68 odst. 3 a § 94 odst. 3: rozhoduje rada,
ale zastupitelstvo si věc může vyhradit a rada ji může svěřit dál. -/
inductive Kdo where
  | zastupitelstvo | rada | zbytkova
  deriving Repr, DecidableEq

/-- Jednání s částkou. V závorce písmena § 59 odst. 3, § 68 odst. 2 a § 89 odst. 2. -/
inductive Jednani where
  | ucast       -- majetková účast na podnikání jiných osob (b, m, d)
  | uver        -- úvěr, zápůjčka, smlouva o společnosti (c, n, a)
  | dluh        -- převzetí dluhu, ručení, přistoupení k závazku (d, o, a)
  | dotace      -- dotace a návratná finanční výpomoc v jednotlivém případě (f, l, b)
  | postoupeni  -- bezúplatné postoupení pohledávek (g, p, g)
  | vklad       -- vklady do obchodních společností a dalších osob (j, q, c)
  | dar         -- darování movitých věcí jedné osobě za rok (k, –, f)
  | prominuti   -- vzdání se práva a prominutí dluhu (l, r, h)
  | zastava     -- zastavení movitých věcí nebo práv (m, s, j)
  deriving Repr, DecidableEq

open Kdo Jednani

/-- Koruny na haléře. -/
def kc (x : Nat) : Nat := 100 * x

/-- Vyhrazeno zastupitelstvu nad hranici, radě do hranice včetně. -/
def doVcetne (hranice castka : Nat) : Kdo := if hranice < castka then zastupitelstvo else rada

/-- Vyhrazeno zastupitelstvu nad hranici, jinak rozhoduje rada jen zbytkově. -/
def nadHranici (hranice castka : Nat) : Kdo := if hranice < castka then zastupitelstvo else zbytkova

/-- § 59 odst. 3 a § 68 odst. 2 a 3: hlavní město Praha. -/
def hmp : Jednani → Nat → Kdo
  | ucast, h =>                                   -- b): „vyšší než“, m): „nižší než“
    if kc 25000000 < h then zastupitelstvo else if h < kc 25000000 then rada else zbytkova
  | uver, h => doVcetne (kc 50000000) h           -- c), n)
  | dluh, h => doVcetne (kc 25000000) h           -- d), o)
  | dotace, h => doVcetne (kc 1000000) h          -- f), l)
  | postoupeni, h => doVcetne (kc 50000000) h     -- g), p)
  | vklad, h => doVcetne (kc 25000000) h          -- j), q)
  | dar, h => nadHranici (kc 10000000) h          -- k), rada vyhrazeno nemá
  | prominuti, h => doVcetne (kc 25000000) h      -- l), r)
  | zastava, h => doVcetne (kc 25000000) h        -- m), s)

/-- § 89 odst. 2 a § 94 odst. 3: městská část. Rada městské části nemá u těchto jednání nic vyhrazeno. -/
def mc : Jednani → Nat → Kdo
  | dotace, h => nadHranici (kc 250000) h         -- b)
  | dar, h => nadHranici (kc 250000) h            -- f)
  | prominuti, h => nadHranici (kc 500000) h      -- h)
  | zastava, h => nadHranici (kc 500000) h        -- j)
  | _, _ => zastupitelstvo                        -- a), c), d), g): bez hranice

end Praha.Rozhodovani
