"""
Deep 3-to-5-Page Flagship Study Chapters — Quantitative Aptitude (P03) & General Agriculture (P04)
--------------------------------------------------------------------------------------------------
Comprehensive, plain-English, zero-to-exam textbook treatments with graded
worked examples (Quant) and authentic TNAU/ICAR agronomic depth (General Agriculture).
"""

from typing import Dict

DEEP_P03_P04: Dict[str, str] = {
    "P03.T01.S02": r"""
#### Deep Study Guide: Percentage — Complete From-Zero Textbook Chapter (With 16 Worked Examples)

Percentage is the backbone of Quantitative Aptitude. Nearly half of all arithmetic questions—Profit and Loss, Discount, Simple and Compound Interest, Data Interpretation, Mixtures, and Population Growth—are simply Percentage wearing a different story. Once you master how percentages behave as fractions and multipliers, you will stop doing messy long multiplication in the exam and start seeing answers almost immediately.

##### 1. What "Per Cent" Truly Means — And Why Fractions Beat Decimals
The Latin phrase *per centum* literally means **"out of every 100"**. Writing $25\%$ simply means $\frac{25}{100} = \frac{1}{4}$.
- **Converting a percentage into a fraction:** Divide by $100$ (drop the $\%$ sign). Example: $12.5\% = \frac{12.5}{100} = \frac{1}{8}$.
- **Converting a fraction or decimal into a percentage:** Multiply by $100$ and attach $\%$. Example: $\frac{3}{8} = \frac{3}{8}\times 100 = 37.5\%$.

Why do top exam scorers switch instantly to fractions? Imagine an exam question asks: *"Find $16\frac{2}{3}\%$ of $486$."* If you multiply $486 \times 16.666\dots \div 100$, you waste 45 seconds and risk a rounding mistake. If you know $16\frac{2}{3}\% = \frac{1}{6}$, you simply divide $486 \div 6 = \mathbf{81}$ in three seconds!

##### 2. Derived Fraction Families (Learn the Base, Unlock Every Multiple!)
Instead of memorizing fifty isolated fractions, learn seven base fractions and derive their multiples mentally:

| Base Fraction | Base % | Common Multiples Used in SSC / ICAR Exams |
|---|---|---|
| **$1/3$** | $33\frac{1}{3}\%$ ($33.33\%$) | $2/3 = 66\frac{2}{3}\%$ |
| **$1/6$** | $16\frac{2}{3}\%$ ($16.67\%$) | $5/6 = 83\frac{1}{3}\%$ |
| **$1/7$** | $14\frac{2}{7}\%$ ($14.28\%$) | $2/7 = 28\frac{4}{7}\%$, $3/7 = 42\frac{6}{7}\%$, $4/7 = 57\frac{1}{7}\%$ |
| **$1/8$** | $12.5\%$ ($12\frac{1}{2}\%$) | $3/8 = 37.5\%$, $5/8 = 62.5\%$, $7/8 = 87.5\%$ |
| **$1/9$** | $11\frac{1}{9}\%$ ($11.11\%$) | $2/9 = 22\frac{2}{9}\%$, $4/9 = 44\frac{4}{9}\%$, $5/9 = 55\frac{5}{9}\%$ |
| **$1/11$** | $9\frac{1}{11}\%$ ($9.09\%$) | $2/11 = 18\frac{2}{11}\%$, $3/11 = 27\frac{3}{11}\%$, $4/11 = 36\frac{4}{11}\%$ |
| **$1/12$** | $8\frac{1}{3}\%$ ($8.33\%$) | $5/12 = 41\frac{2}{3}\%$, $7/12 = 58\frac{1}{3}\%$ |

**Mental Splitting Trick:** Notice that **$x\%$ of $y$ is ALWAYS equal to $y\%$ of $x$**! Need $36\%$ of $25$? Flip it to **$25\%$ of $36 = \frac{1}{4}\times 36 = 9$**! Need $64\%$ of $50$? Flip it to **$50\%$ of $64 = 32$**!

##### 3. The Golden Rule of the Denominator ("Of / Than" Base Identification)
Almost every conceptual error in Percentage comes from putting the **wrong number in the denominator**. Remember one unbreakable rule: **the quantity that comes immediately after the words "of", "than", or "from" (the original / reference value) ALWAYS goes in the denominator!**
- *"What percent **of B** is A?"* $\Rightarrow \frac{A}{B} \times 100$.
- *"By what percent is A more **than B**?"* $\Rightarrow \frac{A - B}{B} \times 100$.
- *"By what percent is B less **than A**?"* $\Rightarrow \frac{A - B}{A} \times 100$.

**Worked Example 1 (Base-Shift Asymmetric Trap):** *Ramesh earns ₹50,000 and Suresh earns ₹40,000. (a) By what % is Ramesh's salary more than Suresh's? (b) By what % is Suresh's salary less than Ramesh's?*
- **Step 1:** Difference $= 50{,}000 - 40{,}000 = ₹10{,}000$.
- **Part (a):** Base is Suresh ($40{,}000$): $\frac{10{,}000}{40{,}000}\times 100 = \mathbf{25\%\text{ more}}$.
- **Part (b):** Base is Ramesh ($50{,}000$): $\frac{10{,}000}{50{,}000}\times 100 = \mathbf{20\%\text{ less}}$.
- **Takeaway:** $+25\%$ going up is NEVER balanced by $-25\%$ coming down—it is balanced by $-20\%$! In general, an increase by fraction $+\frac{a}{b}$ is cancelled by a decrease of $-\frac{a}{b+a}$ (and a decrease of $-\frac{a}{b}$ is cancelled by an increase of $+\frac{a}{b-a}$).

**Worked Example 2 (Using the AB Constant-Product Rule):** *The price of urea rises by $25\%$. By what percentage should a farmer reduce usage so total expenditure stays the same?*
- Since $\text{Price} \times \text{Quantity} = \text{Expenditure (constant)}$, Price increases by $+25\% = +\frac{1}{4}$ (meaning $4 \to 5$).
- Therefore Quantity must move in the reverse ratio $5 \to 4$: drop $= \frac{1}{5} = \mathbf{20\%}$.

**Worked Example 3 (Expenditure Allowed to Change):** *Diesel price rises by $20\%$, and a farmer wants to increase his fuel budget by only $8\%$. By what percentage must he cut diesel consumption?*
- Let original Price $= 100$, Quantity $= 100$, Expenditure $= 10{,}000$.
- New Price $= 120$, New Expenditure $= 10{,}800$.
- New Quantity $= \frac{10{,}800}{120} = 90 \implies$ Consumption reduction $= 100 - 90 = \mathbf{10\%}$.

**Worked Example 4 (Finding Original Price When Quantity Changes):** *A $20\%$ reduction in the price of sugar allows a family to buy $4\text{ kg}$ more sugar for ₹640. Find (a) the reduced price per kg and (b) the original price per kg.*
- **Fast Mental Method:** $20\%$ of ₹640 $= ₹128$ is the money saved, which buys the extra $4\text{ kg}$!
- Therefore **Reduced Price** $= \frac{128}{4} = \mathbf{₹32/\text{kg}}$.
- Since reduced price is $80\%$ ($\frac{4}{5}$) of original price, **Original Price** $= 32 \times \frac{5}{4} = \mathbf{₹40/\text{kg}}$.
- **Check:** At ₹40/kg, ₹640 buys 16 kg; at ₹32/kg, ₹640 buys 20 kg—exactly 4 kg more!

##### 4. Successive Percentage Change (Multiplier Method & Formula)
When a quantity changes by $a\%$ and then the *new* result changes by $b\%$, never simply add $a + b$! Use either:
- **Formula (best for clean integers):** $\text{Net }\% = a + b + \frac{ab}{100}$ (keep signs: $+$ for increase, $-$ for decrease!).
- **Ratio / Multiplier Method (best for fractions like $16\frac{2}{3}\%$, $12.5\%$, or 3+ steps!):** Multiply consecutive ratios `Initial : Final` vertically.

**Worked Example 5 (Two Successive Changes):** *A town's population increases by $15\%$ in year 1 and decreases by $20\%$ in year 2. Find the net percentage change.*
- Using formula: $+15 - 20 + \frac{(15)(-20)}{100} = -5 - 3 = \mathbf{-8\%}$ (an $8\%$ net decrease).

**Worked Example 6 (Three Successive Fraction Changes — Ratio Method):** *A plot's yield rises by $16\frac{2}{3}\\%$ in Year 1, rises by $14\frac{2}{7}\\%$ in Year 2, and drops by $12.5\%$ in Year 3. If initial yield was $24\text{ q/ha}$, find final yield.*
- Year 1 ($+1/6$): $6 \to 7$. Year 2 ($+1/7$): $7 \to 8$. Year 3 ($-1/8$): $8 \to 7$.
- Multiply ratios: Initial $= 6 \times 7 \times 8$; Final $= 7 \times 8 \times 7$. Cancel common $7 \times 8$: Net ratio $= \mathbf{6 : 7}$!
- Since $6\text{ units} = 24\text{ q/ha} \implies 1\text{ unit} = 4 \implies \text{Final yield} = 7 \times 4 = \mathbf{28\text{ q/ha}}$! Look how effortlessly cancelling beats decimals!

**Worked Example 7 (2D Area / Geometry Percentage Change):** *If the length of a rectangular field increases by $30\%$ and its breadth decreases by $10\%$, find the percentage change in area.*
- Area $= L \times B \Rightarrow +30 - 10 + \frac{(30)(-10)}{100} = 20 - 3 = \mathbf{+17\%\text{ increase}}$.
- *Circle / Square Special Case:* If the radius of a circle (or side of a square) increases by $20\%$, Area ($\propto r^2$) changes by $+20 + 20 + \frac{400}{100} = \mathbf{+44\%}$!

##### 5. Population Growth, Machine Depreciation & Reverse-Working
When a population $P$ grows at $r\%$ annually for $n$ years: $P_{\text{future}} = P\left(1 + \frac{r}{100}\right)^n$. When a tractor depreciates at $r\%$ annually: $V_{\text{future}} = V\left(1 - \frac{r}{100}\right)^n$.

**Worked Example 8 (Reverse Depreciation):** *A seed drill depreciates by $10\%$ every year. If its value after 2 years is ₹48,600, find its original purchase price.*
- Ratio per year ($-1/10$): $10 \to 9$. For 2 years: $10^2 : 9^2 = 100 : 81$.
- Given $81\text{ units} = ₹48{,}600 \implies 1\text{ unit} = ₹600 \implies \text{Original Price} = 100 \times 600 = \mathbf{₹60{,}000}$.

##### 6. Income, Expenditure, Savings & "Of the Remaining" Chains
Always watch carefully whether a problem says **"$x\%$ on food and $y\%$ on rent"** (additive: total spent $= (x+y)\%$) OR **"$x\%$ on food and $y\%$ OF THE REMAINING on rent"** (multiplicative chain!).

**Worked Example 9 (Additive vs "Of the Remaining"):** *Meera spends $20\%$ of her monthly salary on house rent, $25\%$ of the **remaining** on food, and $10\%$ of the **remaining** on transport. She saves ₹16,200. Find her monthly salary.*
- Fraction left at each step: $(1 - \frac{1}{5}) = \frac{4}{5}$, then $(1 - \frac{1}{4}) = \frac{3}{4}$, then $(1 - \frac{1}{10}) = \frac{9}{10}$.
- Combined saving fraction $= \frac{4}{5} \times \frac{3}{4} \times \frac{9}{10} = \frac{27}{50}$.
- So $\frac{27}{50} \times \text{Salary} = 16{,}200 \implies \text{Salary} = 16{,}200 \times \frac{50}{27} = 600 \times 50 = \mathbf{₹30{,}000}$.

**Worked Example 10 (Income–Savings Ratio Shift):** *A technician spends $75\%$ of his income. His income rises by $20\%$ and his expenditure rises by $10\%$. Find the percentage increase in his savings.*
- Let Income $= 100 \implies$ Expenditure $= 75$, Savings $= 25$.
- New Income $= 120$; New Expenditure $= 75 \times 1.10 = 82.5$.
- New Savings $= 120 - 82.5 = 37.5$.
- Increase in savings $= \frac{37.5 - 25}{25} \times 100 = \frac{12.5}{25}\times 100 = \mathbf{50\%}$!

##### 7. Examination Pass/Fail Marks & Two-Subject Venn Diagrams
Two classic patterns appear in nearly every Paper-I exam:

**Worked Example 11 (Two-Candidate Pass Threshold):** *Candidate A scores $32\%$ and fails by $16$ marks. Candidate B scores $44\%$ and gets $20$ marks above the passing mark. Find (a) maximum marks and (b) passing percentage.*
- Both candidates are measured against the same passing mark: $32\% + 16 = 44\% - 20$.
- Subtract percentages on one side and add gaps on the other: $(44\% - 32\%) = 16 + 20 \implies \mathbf{12\% = 36\text{ marks}} \implies 1\% = 3\text{ marks}$.
- **Maximum Marks** $= 100 \times 3 = \mathbf{300}$.
- **Pass Marks** $= 32\% \text{ of } 300 + 16 = 96 + 16 = 112 \implies \text{Pass }\% = \frac{112}{300}\times 100 = \mathbf{37\frac{1}{3}\%}$.

**Worked Example 12 (Venn Diagram — Passed in Both Subjects):** *In a test, $70\%$ students passed in English, $65\%$ passed in Maths, and $20\%$ failed in BOTH subjects. If $275$ students passed in both subjects, find total students.*
- **Rule:** Keep every number in the same category (**all Pass** or **all Fail**)!
- Since $20\%$ failed in both, $100\% - 20\% = \mathbf{80\%}$ passed in *at least one* subject!
- By Inclusion–Exclusion: $n(E \cup M) = n(E) + n(M) - n(E \cap M) \implies 80\% = 70\% + 65\% - \text{Both} \implies \text{Passed Both} = 135\% - 80\% = \mathbf{55\%}$.
- Given $55\% = 275 \implies 1\% = 5 \implies \text{Total students} = \mathbf{500}$.

##### 8. Election Problems (Valid, Invalid & Absent Voters)
Always read carefully whether the winner's percentage is stated as a share of **total voter list** or a share of **valid votes**!

**Worked Example 13 (Full 3-Layer Election Problem):** *In a panchayat election between two candidates, $10\%$ of voters did not vote, and $10\%$ of votes cast were declared invalid. The winner got $54\%$ of the **valid votes** and won by $1{,}620$ votes. Find the total voter list.*
- Let Total Voters $= V$. Votes cast $= 0.9V$. Valid votes $= 0.9 \times 0.9V = 0.81V$.
- Winner gets $54\%$ of valid votes; Loser gets $100\% - 54\% = 46\%$ of valid votes.
- Margin $= (54\% - 46\%) = 8\%$ of valid votes $= 0.08 \times 0.81V$.
- Set $0.08 \times 0.81V = 1{,}620 \implies V = \frac{1{,}620}{0.08 \times 0.81} = \frac{2{,}000}{0.08} = \mathbf{25{,}000\text{ voters}}$!

##### 9. Fresh Fruit vs Dry Fruit, Commission & Calculation Error
**Worked Example 14 (Fresh Fruit vs Dry Fruit — Constant Pulp Principle!):** *Fresh grapes contain $80\%$ water, whereas dry raisins contain $20\%$ water. How many kg of dry raisins can be made from $100\text{ kg}$ of fresh grapes?*
- **Core Insight:** Water evaporates, **dry pulp mass NEVER changes!**
- Fresh grapes: $20\%$ pulp $= 20\% \text{ of } 100\text{ kg} = 20\text{ kg}$ pulp.
- Dry raisins: $80\%$ pulp. Let dry weight $= x\text{ kg} \implies 0.80 x = 20 \implies x = \mathbf{25\text{ kg}}$!

**Worked Example 15 (Salesman Commission & Bonus):** *A seed distributor earns $9\%$ commission on total sales plus a $1\%$ bonus on sales above ₹20,000. If his total earning is ₹6,800, find total sales.*
- Give him the extra $1\%$ on the first ₹20,000 as well ($+₹200$): now he earns a flat $10\%$ on ALL sales $= ₹6{,}800 + ₹200 = ₹7{,}000$!
- Therefore $10\% \text{ of Sales} = ₹7{,}000 \implies \text{Total Sales} = \mathbf{₹70{,}000}$!

**Worked Example 16 (Fraction Multiplication Error):** *A student multiplied a number by $\frac{3}{5}$ instead of $\frac{5}{3}$. Find the percentage error.*
- Pick a clean number divisible by both denominators (`LCM(3,5) = 15`).
- True result $= 15 \times \frac{5}{3} = 25$; Wrong result $= 15 \times \frac{3}{5} = 9$.
- Error $= 25 - 9 = 16$ on true base $25 \implies \frac{16}{25}\times 100 = \mathbf{64\%}$!

**Exam trap:** Percentage **points** are NOT the same as **percentage change**! If an interest rate rises from $4\%$ to $6\%$, it rose by **$2$ percentage points**, which is a **$\frac{2}{4}\times 100 = 50\%$ relative increase**!
""",

    "P03.T01.S06": r"""
#### Deep Study Guide: Profit, Loss and Discount — Complete Deep Textbook Chapter (With 15 Worked Examples)

Profit, Loss, and Discount is the single highest-frequency commercial arithmetic chapter in SSC and ICAR Paper-I exams. Everything in this chapter rests on **three price points**—Cost Price (**CP**), Selling Price (**SP**), and Marked/List Price (**MP**)—connected by two directional arrows:

$$\text{CP} \xrightarrow{\text{Profit / Loss \% (always on CP!)}} \text{SP} \xleftarrow{\text{Discount \% (always on MP!)}} \text{MP}$$

Look closely at that diagram. **Profit or Loss is ALWAYS calculated on Cost Price (CP)** unless the question explicitly specifies *"calculated on SP"*. **Discount is ALWAYS calculated on Marked Price (MP)** (also called List Price or Label Price). Because both arrows meet at the exact same **SP**, linking CP directly to MP gives one of the most powerful shortcuts in exam math:

$$\frac{\text{CP}}{\text{MP}} = \frac{100 - D\%}{100 + P\%} \quad \text{(use } 100 - L\% \text{ in case of loss!)}$$

Let us derive why that formula works: $\text{SP} = \text{CP}\times\frac{100+P}{100}$ and $\text{SP} = \text{MP}\times\frac{100-D}{100}$. Equating the two SP expressions cancels $100$ immediately and yields $\frac{\text{CP}}{\text{MP}} = \frac{100-D}{100+P}$!

##### 1. Fundamental CP–SP–Profit/Loss Models

**Worked Example 1 (Direct Multiplier Conversion):** *A power sprayer is sold for ₹5,520 at a profit of $15\%$. Find its cost price and the selling price needed to earn a $25\%$ profit.*
- Profit $15\% = +\frac{3}{20}$, so $\text{CP} : \text{SP} = 20 : 23$.
- Given $23\text{ units} = ₹5{,}520 \implies 1\text{ unit} = ₹240 \implies \text{CP} = 20 \times 240 = \mathbf{₹4{,}800}$.
- For $25\%$ profit ($\times \frac{5}{4}$): New $\text{SP} = 4{,}800 \times \frac{5}{4} = \mathbf{₹6{,}000}$. *(Or directly in one step: $5{,}520 \times \frac{125}{115} = ₹6{,}000$!)*

**Worked Example 2 (CP of $m$ Items Equals SP of $n$ Items):** *The cost price of $25$ seed packets equals the selling price of $20$ seed packets. Find the profit or loss percentage.*
- Write the literal equation: $25\cdot\text{CP} = 20\cdot\text{SP} \implies \frac{\text{CP}}{\text{SP}} = \frac{20}{25} = \frac{4}{5}$.
- Profit $= 5 - 4 = 1$ on base $\text{CP} = 4 \implies \frac{1}{4}\times 100 = \mathbf{25\%\text{ profit}}$.

**Worked Example 3 (Profit/Loss Expressed in Terms of Selling Price of $k$ Items):** *By selling $33\text{ m}$ of drip tubing, a dealer gains an amount equal to the **selling price** of $11\text{ m}$. Find his actual gain percentage.*
- Let SP of $1\text{ m} = ₹1$. Then Total SP $= ₹33$ and Profit $= ₹11$.
- Since $\text{CP} = \text{SP} - \text{Profit} = 33 - 11 = ₹22$, actual Profit $\% = \frac{11}{22}\times 100 = \mathbf{50\%}$! *(Careful! Had the gain equalled the **cost price** of $11\text{ m}$, Profit $\%$ would be $\frac{11}{33}\times 100 = 33\frac{1}{3}\%$!)*

**Worked Example 4 (Profit Calculated on SP Trap):** *A merchant mistakenly calculates his profit as $20\%$ on **selling price**. What is his actual profit percentage on cost price?*
- Let $\text{SP} = 100 \implies \text{Profit} = 20 \implies \text{CP} = 100 - 20 = 80$.
- True Profit $\% = \frac{20}{80}\times 100 = \mathbf{25\%}$!

**Worked Example 5 (Shifting From Loss to Profit):** *A dealer sells a chaff cutter at a $12\%$ loss. Had he sold it for ₹1,350 more, he would have earned a $15\%$ profit. Find the cost price.*
- Moving from $-12\%$ to $+15\%$ spans a gap of $15 - (-12) = \mathbf{27\%}$ of CP!
- Therefore $27\% \text{ of CP} = ₹1{,}350 \implies 1\% = ₹50 \implies \text{CP} = \mathbf{₹5{,}000}$.

**Worked Example 6 (Profit Equals Loss — Midpoint Principle):** *The profit earned by selling a pump for ₹9,400 equals the loss incurred when selling it for ₹6,600. Find its cost price.*
- When Profit $=$ Loss, CP is the exact average of the two selling prices: $\text{CP} = \frac{9{,}400 + 6{,}600}{2} = \mathbf{₹8{,}000}$!
- *Extension:* If Profit is **twice** the Loss, split the gap $(9{,}400 - 6{,}600 = 2{,}800)$ in ratio $2 : 1$ (Loss $= 1$ part, Profit $= 2$ parts), so $\text{CP} = \text{Lower SP} + \frac{1}{3}(\text{Gap})$!

##### 2. Buying at One Rate, Selling at Another (Equalize Quantities!)
**Worked Example 7 (Quantity Equalization Method):** *A vendor buys lemons at $6$ for ₹10 and sells them at $4$ for ₹9. Find his gain or loss percentage.*
- Equalize the number of lemons (`LCM(6, 4) = 12` lemons):
  - CP of 12 lemons $= 2 \times 10 = ₹20$.
  - SP of 12 lemons $= 3 \times 9 = ₹27$.
- Profit $= \frac{27 - 20}{20}\times 100 = \mathbf{35\%\text{ profit}}$!

##### 3. The Identical Selling Price vs Identical Cost Price Distinction
This contrast appears repeatedly in exams—never mix the two!
- **Case A — Identical CP** (two articles bought for ₹5,000 each; one sold at $+20\%$, the other at $-20\%$): Profit $= +₹1{,}000$, Loss $= -₹1{,}000 \implies$ **Net Result = $0\%$ (No Profit, No Loss)**.
- **Case B — Identical SP** (two articles sold for ₹4,800 each; one at $+20\%$, the other at $-20\%$): Always a **Net LOSS of $\frac{x^2}{100}\%$**! Here $\frac{20^2}{100} = \mathbf{4\%\text{ loss}}$.

**Worked Example 8 (Finding Rupee Loss in Same-SP Case):** *In Case B above (each sold for ₹4,800, $+20\%$ and $-20\%$), find the exact rupee loss.*
- Total SP $= 4{,}800 + 4{,}800 = ₹9{,}600$.
- Since net loss is $4\%$, Total SP represents $96\%$ of Total CP: $\text{Total CP} = \frac{9{,}600}{0.96} = ₹10{,}000$.
- **Exact Loss** $= 10{,}000 - 9{,}600 = \mathbf{₹400}$! *(Check individually: $\text{CP}_1 = 4{,}800/1.2 = 4{,}000$; $\text{CP}_2 = 4{,}800/0.8 = 6{,}000$; Total CP $= 10{,}000$!)*

##### 4. Dishonest Shopkeeper & False Weight Problems (One Clean Unified Ratio!)
All false-weight tricks collapse into one rule: **write `Money Paid / Goods Given` vs `Money Received / Goods Taken`** (or use direct ratios of what actually leaves vs enters the shopkeeper's pocket!):

**Worked Example 9 (False Weight Alone):** *A trader promises to sell rice at cost price but uses an $800\text{ g}$ weight instead of $1{,}000\text{ g}$. Find his profit percentage.*
- Shopkeeper pays for only $800\text{ g}$ (his true CP $= 800$) and collects money for $1{,}000\text{ g}$ (his SP $= 1{,}000$).
- Profit $\% = \frac{1{,}000 - 800}{800}\times 100 = \frac{200}{800}\times 100 = \mathbf{25\%}$ (NOT $20\%$!).

**Worked Example 10 (Combined Markup + False Weight):** *A grain trader marks his wheat $20\%$ above CP and also gives only $900\text{ g}$ instead of $1{,}000\text{ g}$. Find his overall profit percentage.*
- Price ratio: $100 \to 120$ ($5 \to 6$).
- Weight fraud ratio (pays for $900$, charges for $1{,}000$): $900 \to 1{,}000$ ($9 \to 10$).
- Multiply both ratios: $\text{CP} : \text{SP} = (5 \times 9) : (6 \times 10) = 45 : 60 = \mathbf{3 : 4}$.
- Overall profit $= \frac{4 - 3}{3}\times 100 = \mathbf{33\frac{1}{3}\%}$!

**Worked Example 11 (Cheating Both While Buying AND While Selling):** *A merchant cheats by $10\%$ while buying (takes $1{,}100\text{ g}$ for the price of $1{,}000\text{ g}$) and cheats by $10\%$ while selling (gives $900\text{ g}$ for the price of $1{,}000\text{ g}$). Find his true profit percentage.*
- Careful! Many students carelessly apply $10 + 10 + 1 = 21\%$ (which assumes price cheating, not weight cheating!).
- For physical weight cheating: He pays for $1{,}000\text{ g}$ and gets $1{,}100\text{ g}$, then sells every $900\text{ g}$ as $1{,}000\text{ g}$.
- So his effective CP : SP $= 900 : 1{,}100 = 9 : 11 \implies \text{Profit }\% = \frac{2}{9}\times 100 = \mathbf{22\frac{2}{9}\%}$!

##### 5. Marked Price, Markup %, Successive Discounts & "Buy $x$ Get $y$ Free"
**Worked Example 12 (Using the CP : MP Ratio Directly):** *After allowing a $10\%$ discount on marked price, a shopkeeper still earns a $26\%$ profit. If the cost price is ₹1,500, find the marked price and markup percentage.*
- Directly from $\frac{\text{CP}}{\text{MP}} = \frac{100 - D}{100 + P} = \frac{100 - 10}{100 + 26} = \frac{90}{126} = \mathbf{\frac{5}{7}}$.
- Since $5\text{ units} = ₹1{,}500 \implies 1\text{ unit} = ₹300 \implies \text{MP} = 7 \times 300 = \mathbf{₹2{,}100}$.
- Markup $\% = \frac{7 - 5}{5}\times 100 = \mathbf{40\%}$ above CP!

**Worked Example 13 (Successive Discounts — 3 Discounts):** *Find the single equivalent discount for successive discounts of $20\%$, $10\%$, and $5\%$.*
- Step 1 ($20\%$ & $10\%$): $20 + 10 - \frac{20\times 10}{100} = 28\%$.
- Step 2 ($28\%$ & $5\%$): $28 + 5 - \frac{28\times 5}{100} = 33 - 1.4 = \mathbf{31.6\%}$.
- *(Check by multiplier: $100 \times 0.8 \times 0.9 \times 0.95 = 68.4 \implies 100 - 68.4 = 31.6\%$!)*

**Worked Example 14 ("Buy 5 Get 3 Free" + Additional Cash Discount):** *A store offers "Buy 5 bags, get 3 bags free" plus an extra $10\%$ cash discount. Find the total effective discount percentage.*
- Customer receives $5 + 3 = 8$ bags (MP of 8 bags $= 8$) and pays for $5$ bags before cash discount: free-item discount $= \frac{3}{8} = 37.5\%$.
- With extra $10\%$ cash discount, final paid $= 5 \times 0.9 = 4.5$ out of $8$.
- Total discount $= \frac{8 - 4.5}{8}\times 100 = \frac{3.5}{8}\times 100 = \mathbf{43.75\%}$!

**Worked Example 15 (Part-by-Part Sales — Weighted Average Profit):** *A trader buys 120 bags of fertilizer. He sells $\frac{1}{3}$ of them at $15\%$ profit, $\frac{1}{4}$ at $20\%$ profit, and the remainder at $12\%$ profit. Find his overall profit percentage.*
- Remaining fraction $= 1 - \frac{1}{3} - \frac{1}{4} = \frac{5}{12}$.
- Weighted average profit $= \left(\frac{1}{3}\times 15\right) + \left(\frac{1}{4}\times 20\right) + \left(\frac{5}{12}\times 12\right) = 5 + 5 + 5 = \mathbf{15\%}$!

**Exam trap:** If an item is sold at $10\%$ discount and gives $20\%$ profit, what happens when **NO discount** is given (sold at MP)? Simply use $\frac{\text{CP}}{\text{MP}} = \frac{90}{120} = \frac{3}{4}$: selling at MP means $\text{SP} = \text{MP} = 4$ on $\text{CP} = 3 \implies$ Profit jumps to $\frac{1}{3}\times 100 = \mathbf{33\frac{1}{3}\%}$ (NOT $20\% + 10\% = 30\%$!).
""",

    "P03.T01.S09": r"""
#### Deep Study Guide: Time, Speed, Distance, Trains & Boats (With 12 Worked Examples)

Every single problem in Time–Speed–Distance, Trains, Boats & Streams, and Circular Races obeys one three-variable equation:

$$\text{Distance } (D) = \text{Speed } (S) \times \text{Time } (T)$$

Even more valuable for fast exam solving are the **three proportionality laws** hidden inside $D = S \times T$:
1. **When Distance is constant:** Speed and Time are **inversely proportional** ($S_1 : S_2 = T_2 : T_1$). If you walk $\frac{3}{4}$ as fast, you take $\frac{4}{3}$ as long!
2. **When Time is constant** (e.g., two people start at the same time and meet): Distance covered is **directly proportional** to Speed ($D_1 : D_2 = S_1 : S_2$).
3. **Unit conversion without error:**
   - $\text{km/h} \to \text{m/s}$: multiply by **$\frac{5}{18}$** (memorize: $18\text{ km/h} = 5\text{ m/s}$, $36 = 10$, $54 = 15$, $72 = 20$, $90 = 25$, $108 = 30$).
   - $\text{m/s} \to \text{km/h}$: multiply by **$\frac{18}{5}$**.

##### 1. Constant-Distance Inverse Ratio & Early/Late Arrival Problems
**Worked Example 1 (Early vs Late Office/Farm Commute):** *Walking at $4\text{ km/h}$, a worker reaches his farm $15$ minutes late. Walking at $6\text{ km/h}$, he reaches $10$ minutes early. Find the distance.*
- **Ratio Method (Fastest!):** Speed ratio $S_1 : S_2 = 4 : 6 = 2 : 3 \implies$ Time ratio $T_1 : T_2 = 3 : 2$.
- Time difference $= 15\text{ min late} - (-10\text{ min early}) = 25\text{ minutes} = \frac{25}{60}\text{ h}$.
- Since $3 - 2 = 1\text{ unit} = 25\text{ min}$, $T_1 = 3 \times 25 = 75\text{ min} = \frac{5}{4}\text{ h}$.
- Distance $= S_1 \times T_1 = 4 \times \frac{5}{4} = \mathbf{5\text{ km}}$! *(Formula check: $D = \frac{S_1 S_2}{|S_1 - S_2|} \times \Delta T = \frac{4\times 6}{2}\times \frac{25}{60} = 5\text{ km}$.)*

**Worked Example 2 (Walking at $\frac{a}{b}$ of Usual Speed):** *Walking at $\frac{5}{7}$ of his usual speed, a surveyor is $12$ minutes late. Find his usual travel time.*
- Speed ratio $= 7 : 5 \implies$ Time ratio $= 5 : 7$.
- Extra time $= 7 - 5 = 2\text{ units} = 12\text{ min} \implies 1\text{ unit} = 6\text{ min} \implies \text{Usual time} = 5 \times 6 = \mathbf{30\text{ minutes}}$.

##### 2. Average Speed & Stoppage Time Per Hour
- **Universal formula:** $\text{Average Speed} = \frac{\text{Total Distance}}{\text{Total Time}}$ (NEVER simply average the two speeds unless the *times* are equal!).
- **Equal distances at $x$ and $y$:** $v_{\text{avg}} = \frac{2xy}{x+y}$. **Three equal distances at $x, y, z$:** $v_{\text{avg}} = \frac{3xyz}{xy+yz+zx}$.
- **Stoppage time per hour:** If a bus/train runs at $S_{\text{without}}$ without stops and $S_{\text{with}}$ including stops, it stops for **$\frac{S_{\text{without}} - S_{\text{with}}}{S_{\text{without}}} \times 60$ minutes per hour**!

**Worked Example 3 (Stoppages):** *Excluding stoppages, a train averages $60\text{ km/h}$; including stoppages, it averages $45\text{ km/h}$. How many minutes does it stop per hour?*
- Stoppage per hour $= \frac{60 - 45}{60} \times 60 = \mathbf{15\text{ minutes/hour}}$.

##### 3. Relative Speed, Thief–Police Chase & Meeting-Point Formula
- **Opposite directions (approaching each other):** $S_{\text{rel}} = S_1 + S_2$.
- **Same direction (chasing / overtaking):** $S_{\text{rel}} = |S_1 - S_2|$.

**Worked Example 4 (Head-Start Chase):** *A cyclist starts at 8:00 AM at $15\text{ km/h}$. A motorcyclist leaves the same spot at 10:00 AM at $45\text{ km/h}$. When and how far away will the motorcyclist catch up?*
- In 2 hours (8 to 10 AM), cyclist gains a head start of $15 \times 2 = 30\text{ km}$.
- Relative closing speed $= 45 - 15 = 30\text{ km/h}$.
- Catch-up time $= \frac{30}{30} = 1\text{ hour}$ → at **11:00 AM**, at distance $45 \times 1 = \mathbf{45\text{ km}}$.

**Worked Example 5 (Post-Meeting Time Square-Root Formula):** *Two trains start simultaneously from Delhi and Agra towards each other. After crossing each other, they take $4\text{ hours}$ and $9\text{ hours}$ respectively to reach their destinations. If the first train's speed is $60\text{ km/h}$, find the second train's speed.*
- Classic exact theorem: **$\frac{S_1}{S_2} = \sqrt{\frac{T_2}{T_1}}$**!
- Here $\frac{60}{S_2} = \sqrt{\frac{9}{4}} = \frac{3}{2} \implies S_2 = 60 \times \frac{2}{3} = \mathbf{40\text{ km/h}}$!

##### 4. Complete Train Crossing Rules (4 Exact Cases)
1. **Train crosses a stationary point** (pole, tree, standing person): Distance $= L_{\text{train}}$; Speed $= S_{\text{train}}$.
2. **Train crosses a stationary length** (platform, bridge, tunnel, parked train): Distance $= L_{\text{train}} + L_{\text{platform}}$; Speed $= S_{\text{train}}$.
3. **Train crosses a moving person/cyclist:** Distance $= L_{\text{train}}$; Speed $= S_{\text{train}} \pm S_{\text{person}}$.
4. **Two trains cross each other:** Distance $= L_1 + L_2$; Speed $= S_1 \pm S_2$.

**Worked Example 6 (Pole + Platform Together):** *A train crosses an electric pole in $12\text{ s}$ and a $300\text{ m}$ long platform in $27\text{ s}$. Find its speed (in km/h) and length.*
- The extra $27 - 12 = 15\text{ s}$ is spent strictly covering the $300\text{ m}$ platform!
- Speed $= \frac{300}{15} = 20\text{ m/s} = 20 \times \frac{18}{5} = \mathbf{72\text{ km/h}}$.
- Train length $= 20\text{ m/s} \times 12\text{ s} = \mathbf{240\text{ m}}$!

**Worked Example 7 (Two Trains Opposite Directions):** *Two trains of lengths $180\text{ m}$ and $220\text{ m}$ run in opposite directions at $54\text{ km/h}$ and $36\text{ km/h}$. How long do they take to cross completely?*
- Total distance $= 180 + 220 = 400\text{ m}$; Relative speed $= 54 + 36 = 90\text{ km/h} = 25\text{ m/s}$.
- Time $= \frac{400}{25} = \mathbf{16\text{ seconds}}$.

##### 5. Boats and Streams (Zero-Confusion System)
Let $u =$ speed of boat in still water, $v =$ speed of river current ($u > v$):
- **Downstream (with current):** $D = u + v$ · **Upstream (against current):** $U = u - v$.
- **Reverse Recovery:** $u = \frac{D + U}{2}$ and $v = \frac{D - U}{2}$.

**Worked Example 8 (Round-Trip River Time):** *A motorboat's speed in still water is $10\text{ km/h}$ and the stream flows at $2\text{ km/h}$. It takes $5\text{ hours}$ to row to a ghat and return. Find the one-way distance.*
- $D = 10 + 2 = 12\text{ km/h}$; $U = 10 - 2 = 8\text{ km/h}$.
- Total time: $\frac{d}{12} + \frac{d}{8} = 5 \implies \frac{2d + 3d}{24} = 5 \implies \frac{5d}{24} = 5 \implies d = \mathbf{24\text{ km}}$! *(Formula shortcut: $d = \frac{T(u^2 - v^2)}{2u} = \frac{5(100-4)}{20} = 24\text{ km}$.)*

**Worked Example 9 (Upstream + Downstream Simultaneous Pair):** *A boat goes $30\text{ km}$ upstream and $44\text{ km}$ downstream in $10\text{ h}$; it goes $40\text{ km}$ upstream and $55\text{ km}$ downstream in $13\text{ h}$. Find $u$ and $v$.*
- Spot clean divisors: $44$ and $55$ are multiples of **$11$**! Try $D = 11$: downstream times are $4\text{ h}$ and $5\text{ h}$.
- Remaining upstream times are $6\text{ h}$ ($30/6 = 5$) and $8\text{ h}$ ($40/8 = 5$)—exact match **$U = 5$**!
- Hence $u = \frac{11+5}{2} = \mathbf{8\text{ km/h}}$ and $v = \frac{11-5}{2} = \mathbf{3\text{ km/h}}$!

##### 6. Linear & Circular Track Races
- **"A beats B by 50 m in a 500 m race"** means when A runs $500\text{ m}$, B runs $450\text{ m}$ in the exact same time $\implies S_A : S_B = 500 : 450 = 10 : 9$.
- **Circular Track of length $L$:**
  - Time to **meet for the first time anywhere**: $t_{\text{first}} = \frac{L}{S_{\text{rel}}}$ (where $S_{\text{rel}} = S_1 + S_2$ for opposite, $|S_1 - S_2|$ for same direction).
  - Time to **meet again at the starting point**: $\text{LCM}\left(\frac{L}{S_1}, \frac{L}{S_2}\right)$.

**Worked Example 10 (Circular Track):** *Two runners start together on a $600\text{ m}$ circular track at $6\text{ m/s}$ and $4\text{ m/s}$ in the same direction. (a) When do they meet first? (b) When do they meet at the starting line?*
- (a) First meeting anywhere $= \frac{600}{6 - 4} = \mathbf{300\text{ s}}$ (5 min).
- (b) Lap times are $\frac{600}{6} = 100\text{ s}$ and $\frac{600}{4} = 150\text{ s} \implies \text{LCM}(100, 150) = \mathbf{300\text{ s}}$.

**Worked Example 11 (Two-Part Speed Split):** *A farmer travels $300\text{ km}$ partly by train ($60\text{ km/h}$) and partly by bus ($40\text{ km/h}$) in $6\text{ hours}$. Find distance travelled by train.*
- By Alligation on average speed $= \frac{300}{6} = 50\text{ km/h}$: Time ratio (Train : Bus) $= (50-40) : (60-50) = 10 : 10 = 1 : 1 \implies 3\text{ h}$ each!
- Distance by train $= 60 \times 3 = \mathbf{180\text{ km}}$.

**Worked Example 12 (Train Passing a Sitting Passenger in Another Train):** *A $150\text{ m}$ train at $60\text{ km/h}$ passes a passenger sitting inside a $200\text{ m}$ train going the opposite way at $48\text{ km/h}$. How long does it take to pass the passenger?*
- **Classic Trap!** The passenger is a *moving point*, so ignore the $200\text{ m}$ length of the passenger's train! Distance $= 150\text{ m}$; Relative speed $= 60 + 48 = 108\text{ km/h} = 30\text{ m/s} \implies$ Time $= \frac{150}{30} = \mathbf{5\text{ seconds}}$!
""",

    "P04.A02": r"""
#### Deep Agronomic Study Guide: Complete Cultivation Science of Rice, Wheat, Maize & Millets (TNAU / ICAR Reference)

To master General Agriculture from the ground up, studying cereal cultivation as a connected agronomic system—climate, soil, seed rate, nursery/sowing, critical water stages, nutrient schedules, physiological disorders, and crop protection—makes every exam question logical rather than rote.

##### 1. Rice (*Oryza sativa*, $2n = 24$, Poaceae) — Complete Field Package
Rice is India's most important food crop, grown across three distinct seasons: **Aus / Autumn** (sown May–June, harvested Sept–Oct), **Aman / Kharif / Winter** (sown June–July, harvested Nov–Dec — accounts for ~84% of Indian rice!), and **Boro / Summer / Spring** (sown Nov–Dec, harvested March–April, highest productivity per hectare in eastern India).

- **Three Ecogeographical Subspecies:** *Indica* (grown in India, tropical, tall/semi-dwarf, long non-sticky grains), *Japonica* (Japan/Korea, temperate, short round sticky grains, high fertilizer response), and *Javanica* (Indonesia, "Bulu" rice, sturdy straw, awned grains).
- **Nursery Systems & Transplanting Methods:**
  - **Wet Nursery:** Raised puddled seedbeds; $1/10\text{th}$ of main field area ($1{,}000\text{ m}^2$ nursery for $1\text{ ha}$); seedlings ready in **21–25 days** (4-leaf stage).
  - **Dapog Method** *(introduced from IRRI, Philippines)*: Seedlings grown on a flat polythene sheet/banana leaf/concrete floor **without soil** using only water; needs just **$25\text{–}30\text{ m}^2$** area per hectare; seedlings ready in **11–14 days**!
  - **SRI (System of Rice Intensification)** *(developed by Fr. Henri de Laulanié in Madagascar)*: Uses ultra-young **8–12 day old single seedlings** (`1 seedling/hill`!), wide square spacing (**$25 \times 25\text{ cm}$**), low seed rate (**$5\text{–}8\text{ kg/ha}$** vs $40\text{–}50\text{ kg/ha}$ conventional!), alternate wetting and drying (moist, non-flooded soil — saves **30–40% water**!), mechanical **Cono-weeder** to aerate soil, and organic compost.
  - **Direct Seeded Rice (DSR) & Aerobic Rice:** Sown directly into dry/moist unpuddled soil (`20–25 kg/ha`), eliminating puddling labour, cutting methane ($\text{CH}_4$) emissions, and saving water—requires timely pre-emergence herbicide (*Pendimethalin*) followed by *Bispyribac-sodium* at 20–25 DAS.
- **Submerged Rice Soil Chemistry & Nitrogen Management:** Flooded rice soil forms a thin **oxidized zone** ($1\text{–}10\text{ mm}$ at the surface) above a deep **reduced (anaerobic) zone**. If nitrate ($\text{NO}_3^-$) enters the reduced zone, denitrifying bacteria convert it to $\text{N}_2/\text{N}_2\text{O}$ gas and lose it! Therefore, **ammoniacal fertilizers (Ammonium Sulphate) or amide (Neem-Coated Urea)** placed into the **reduced zone** (or **Urea Super Granules — USG** placed deep at root zone) give highest Nitrogen Use Efficiency (NUE). **Leaf Colour Chart (LCC)** (critical value 4 for transplanted rice) guides real-time top-dressing. **Biofertilizers:** **Azolla** (*Azolla pinnata* harbouring *Anabaena azollae* — fixes $30\text{–}50\text{ kg N/ha}$) and **Blue-Green Algae (BGA)** (*Nostoc, Anabaena, Tolypothrix* — fixes $20\text{–}30\text{ kg N/ha}$).
- **Water Requirement & Critical Stages:** Total water requirement $= \mathbf{1{,}200\text{–}1{,}500\text{ mm}}$ (~$3{,}000\text{–}5{,}000\text{ L}$ water per kg rice — lowest WUE among cereals!). **Most critical moisture stages:** **Booting / Panicle Initiation (PI)** and **Heading / Flowering**. Drain water 10–15 days before harvest for uniform ripening.
- **Physiological Disorders & Key Pests/Diseases:**
  - **Khaira Disease:** **Zinc ($\text{Zn}$) deficiency** (discovered by **Y.L. Nene, 1966** at Pantnagar — rusty brown spots on lower leaves; cured by $5\text{ kg ZnSO}_4 + 2.5\text{ kg}$ slaked lime in $1{,}000\text{ L}$ water/ha).
  - **Akiochi Disease:** **Hydrogen sulphide ($\text{H}_2\text{S}$) toxicity** in ill-drained, iron-deficient soils (causes root blackening; avoid ammonium sulphate here!).
  - **Major Diseases:** Blast (*Magnaporthe oryzae*), Bacterial Leaf Blight (*Xanthomonas oryzae* — *kresek* + ooze test), Brown Spot (*Bipolaris oryzae* — 1943 Bengal Famine), Sheath Blight (*Rhizoctonia solani*), Tungro Virus (vector: Green Leafhopper *Nephotettix virescens*), False Smut (*Ustilaginoidea virens*).
  - **Major Pests:** Yellow Stem Borer (*Scirpophaga incertulas* — dead heart & white ear), Brown Planthopper (*Nilaparvata lugens* — hopper burn), Gall Midge (*Orseolia oryzae* — silver shoot/onion leaf), Gundhi Bug (*Leptocorisa acuta* — chaffy grains with foul smell at milky stage!).

##### 2. Wheat (*Triticum aestivum*, $2n = 6x = 42$, Allohexaploid) — Complete Field Package
Wheat is India's premier **Rabi** crop. Three cultivated species matter for ICAR exams:
- ***Triticum aestivum*** (Bread wheat, hexaploid $2n=42$, ~87% of Indian area — contains **gluten** for chapati/bread).
- ***Triticum durum*** (Macaroni/Pasta/Suji wheat, tetraploid $2n=28$, ~12% area — central & peninsular India, drought/rust tolerant).
- ***Triticum dicoccum*** (Emmer/Khapli wheat, tetraploid $2n=28$, ~1% area — Karnataka/Maharashtra/Tamil Nadu, prized for *upma/dalia*).
- **Dwarfing Genes & Sowing Depth:** **Norin-10** (Japanese dwarf carrying *Rht1* & *Rht2* genes) transformed Indian yields via *Lerma Rojo 64A*, *Sonora-64*, *Kalyan Sona*, *Sonalika*, and modern stars like **HD-2967, HD-3086, DBW-187 (Karan Vandana), DBW-303**. Because dwarf wheats have a **short coleoptile**, sow strictly at **$4\text{–}5\text{ cm}$ depth** (deeper sowing traps seedlings underground!).
- **Seed Rate & Sowing Windows:** Timely irrigated (1st fortnight of Nov): **$100\text{ kg/ha}$**, spacing $22.5\text{ cm}$ between rows. Late sown (Dec) or rainfed: **$125\text{ kg/ha}$**, closer rows $18\text{ cm}$. **FIRB (Furrow Irrigated Raised Bed)** saves 25% seed and 25–30% water; **Zero-Tillage Drill** (after rice harvest) advances sowing by 10–15 days, stops paddy stubble burning, and reduces *Phalaris minor* emergence!
- **Six Critical Irrigation Stages (Bhardwaj & Wright):**
  1. **CRI (Crown Root Initiation) — 21 DAS** *(THE SINGLE MOST CRITICAL STAGE! If a farmer has only 1 irrigation, give it at CRI!)*
  2. **Tillering** (40–45 DAS)
  3. **Late Jointing** (60–65 DAS)
  4. **Flowering / Heading** (80–85 DAS)
  5. **Milking** (100–105 DAS)
  6. **Dough** (115–120 DAS)
- **Weeds & Diseases:** **Mimicry weed** ***Phalaris minor*** *(Gullidanda / Canary grass)* looks identical to wheat seedlings before flowering (controlled by **Sulfosulfuron**, **Clodinafop-propargyl**, or **Pinoxaden** after resistance developed to Isoproturon!). Broadleaf weeds (*Chenopodium album*, *Melilotus*) controlled by **2,4-D** or **Metsulfuron-methyl** at 30–35 DAS. **Diseases:** Three Rusts (Black/Stem *Puccinia graminis tritici*, Brown/Leaf *P. triticina*, Yellow/Stripe *P. striiformis*), **Loose Smut** (*Ustilago segetum tritici* — internally seed-borne → solar heat treatment / Carboxin), **Karnal Bunt** (*Tilletia indica* — "cancer of wheat", foul trimethylamine smell!), **Ear Cockle / Tundu** (nematode *Anguina tritici* + bacterium *Clavibacter tritici* — seed floatation in 20% brine removes galls!).

##### 3. Maize (*Zea mays*, $2n = 20$) & Nutri-Cereals (Millets) — Key Agronomic Contrasts
- **Maize ("Queen of Cereals", $C_4$, Monoecious, Protandrous!):** Male flower = **Tassel** (top, sheds pollen first — *protandry* promotes cross-pollination!); female flower = **Cob / Ear** with **Silk**. **Critical irrigation stages:** **Tasseling** and **Silking** (moisture stress here causes barren cobs!). Seven botanical kernel groups: *Indentata* (Dent — USA), *Indurata* (Flint — India), *Everta* (Popcorn), *Saccharata* (Sweet corn), *Amylacea* (Flour corn), *Ceratina* (Waxy corn), *Tunicata* (Pod corn). **Quality Protein Maize (QPM):** carries ***opaque-2*** gene doubling **Lysine** and **Tryptophan** (*Shaktiman-1/2, HQPM-1, Vivek QPM-9*). **Major new pest:** **Fall Armyworm** (*Spodoptera frugiperda* — ragged whorl holes + sawdust-like frass, entered India in 2018!).
- **Sorghum (*Sorghum bicolor*, "Camel Crop"):** Tolerates drought via waxy leaf bloom and deep roots. **Exam Trap:** Young stressed sorghum (<45 days) contains **Dhurrin**, which releases toxic **HCN (Prussic acid)** fatal to cattle—never graze drought-stressed young sorghum; wait until **50% flowering**! **Sorghum Sickness:** wide C:N ratio of sorghum stubbles temporarily immobilizes soil nitrogen for the next crop (add extra 25% basal N!). Major weed: ***Striga*** (root hemi-parasite!).
- **Pearl Millet (*Pennisetum glaucum* / Bajra):** Most drought-tolerant cereal; **protogynous** (stigmas emerge before anthers); major diseases: **Downy Mildew / Green Ear** (*Sclerospora graminicola*) and **Ergot** (*Claviceps fusiformis* — honeydew + toxic sclerotia!).
- **Small Millets (Shree Anna — International Year of Millets 2023):** **Finger Millet / Ragi** (*Eleusine coracana* — richest cereal in **Calcium: ~344 mg/100 g**!), **Foxtail Millet / Kangni** (*Setaria italica*), **Kodo Millet** (*Paspalum scrobiculatum*), **Proso Millet** (*Panicum miliaceum*), **Barnyard Millet** (*Echinochloa frumentacea*), **Little Millet** (*Panicum sumatrense*).
""",

    "P04.A04": r"""
#### Deep Agronomic Study Guide: Soil Architecture, 17 Essential Nutrients, Fertilizer Numericals & Problem Soils

Soil is not dead dirt—it is a living, three-phase dynamic body whose ideal agricultural volume composition is **50% solid space** (**45% mineral matter + 5% organic matter**) and **50% pore space** (**25% soil water + 25% soil air**). Understanding soil genesis, colloids, nutrient mobility, and reclamation chemistry lets you solve both Paper-I General Agriculture and Paper-II Soil Science questions with complete clarity.

##### 1. Soil Formation (*Dokuchaev* & *Jenny's* Equation) and the Master Soil Profile
Russian scientist **V.V. Dokuchaev** ("Father of Soil Science") and **Hans Jenny (1941)** showed that soil ($S$) is a function of five factors: **$S = f(cl, o, r, p, t)$**:
- **Active Factors:** **Climate ($cl$)** (rainfall & temperature drive weathering and leaching) and **Organisms / Biosphere ($o$)** (vegetation, microbes, burrowing fauna).
- **Passive Factors:** **Parent Material ($p$)**, **Relief / Topography ($r$)**, and **Time ($t$)**.

A vertical slice through undisturbed soil reveals distinct **Master Horizons**:
- **`O` Horizon:** Organic litter layer (fresh/decomposing leaves; prominent in forest soils, usually absent in ploughed arable fields).
- **`A` Horizon (Topsoil / Zone of Eluviation):** Dark, humus-rich, biologically active ploughing zone (`Ap`); clay and iron oxides wash downward (*eluviation*).
- **`E` Horizon:** Light-coloured leached zone of maximum eluviation (common in humid forest Podzols).
- **`B` Horizon (Subsoil / Zone of Illuviation):** Accumulates leached clay, iron/aluminium oxides, and carbonates (*illuviation*). **`A + B` together form the `Solum` (True Soil)!**
- **`C` Horizon:** Partially weathered parent rock material (**`A + B + C` together form the `Regolith`!**).
- **`R` Horizon:** Unweathered consolidated bedrock.

##### 2. All 17 Essential Plant Nutrients — Arnon & Stout Criteria, Forms & Deficiency Diagnostics
**Arnon & Stout (1939)** (refined by Arnon, 1954) laid down three strict criteria of essentiality: (1) Without the element, the plant cannot complete its life cycle; (2) Its deficiency is specific and cannot be corrected by any other element; (3) It is directly involved in plant metabolism. **Nickel ($\text{Ni}$)** was added as the **17th essential element** (Brown et al., 1987 — active metal centre of the enzyme **Urease**!).
- **Basic / Structural (3 — from air & water):** $\text{C, H, O}$ (~96% of plant dry weight).
- **Primary Macronutrients (3):** $\text{N, P, K}$.
- **Secondary Macronutrients (3):** $\text{Ca, Mg, S}$.
- **Micronutrients / Trace Elements (8):** $\text{Fe, Mn, Zn, Cu, B, Mo, Cl, Ni}$.
- **Beneficial Elements (not universally essential, helpful to specific crops):** **Silicon ($\text{Si}$)** (rice/sugarcane — strengthens stem & resists blast/borer!), **Sodium ($\text{Na}$)** (sugarbeet), **Cobalt ($\text{Co}$)** (legume N-fixation / Vitamin $B_{12}$), **Vanadium ($\text{V}$)**, **Selenium ($\text{Se}$)**.

**How to Diagnose ANY Nutrient Deficiency Instantly by Leaf Position (Mobility Rule!):**
- **Mobile inside the plant ($\text{N, P, K, Mg, Mo}$):** When soil runs short, the plant pulls these nutrients out of old leaves to feed new shoots → **Deficiency symptoms appear FIRST on OLDER (LOWER) LEAVES!**
  - **Nitrogen ($\text{N}$):** Uniform pale yellow chlorosis starting at tips of older leaves (`V-shaped yellowing` in maize); stunted growth.
  - **Phosphorus ($\text{P}$):** Dark green to **purplish/reddish coloration** on older leaves (anthocyanin accumulation); poor root growth ("Key of Life" / energy currency ATP).
  - **Potassium ($\text{K}$):** **Marginal scorching / burning** along edges of older leaves; hidden hunger; regulates stomatal opening & drought/disease resistance ("Quality element").
  - **Magnesium ($\text{Mg}$):** **Interveinal chlorosis** on older leaves (veins stay green, spaces turn yellow; central atom of **Chlorophyll**!).
  - **Molybdenum ($\text{Mo}$):** **Whiptail of cauliflower**; essential for **Nitrogenase** & **Nitrate Reductase**; ONLY micronutrient whose availability **INCREASES at higher (alkaline) pH**!
- **Moderately Mobile ($\text{Zn}$):** Appears on middle-to-upper leaves — **Khaira of rice**, **White bud of maize**, **Little leaf of citrus/brinjal/cotton**, **Mottle leaf of citrus** (needed for **Tryptophan → Auxin IAA** synthesis!).
- **Immobile inside the plant ($\text{S, Fe, Mn, Cu, Cl}$):** Cannot move out of older leaves → **Symptoms appear FIRST on YOUNGER (UPPER) LEAVES!**
  - **Sulphur ($\text{S}$):** Uniform yellowing of **younger** leaves (contrast with N on older leaves!); **Tea yellows**; boosts oil % in oilseeds and pungency in onion/garlic/mustard!
  - **Iron ($\text{Fe}$):** Sharp **interveinal chlorosis** on youngest leaves (especially in calcareous high-pH soils; lime-induced chlorosis!).
  - **Manganese ($\text{Mn}$):** **Grey speck of oats**, **Marsh spot of pea**, **Pahala blight of sugarcane**; essential for water photolysis in PS-II!
  - **Copper ($\text{Cu}$):** **Dieback & Exanthema of citrus**, **Reclamation disease** of cereals in peat soils.
- **Strictly Immobile at Growing Tips ($\text{Ca, B}$):** **Symptoms kill TERMINAL BUDS, root tips & fruits!**
  - **Calcium ($\text{Ca}$):** **Blossom-end rot (BER) of tomato**, **Bitter pit of apple**, **Tip burn of lettuce**, **Popping (empty pods) of groundnut**; builds middle lamella (calcium pectate).
  - **Boron ($\text{B}$):** **Hollow heart & Browning of cauliflower**, **Heart rot of sugarbeet**, **Hen & Chicken disorder of grape**, **Fruit cracking in pomegranate/litchi**, **Internal necrosis of aonla/mango**; vital for pollen tube growth and sugar translocation!

##### 3. Worked Fertilizer Dose Numericals (Guaranteed Exam Marks!)
**Worked Example 1 (Single Fertilizer — Urea):** *A wheat crop requires $120\text{ kg N/ha}$. How much Urea ($46\%\text{ N}$) is needed?*
$$\text{Urea required} = \frac{100}{46} \times 120 = 2.174 \times 120 = \mathbf{260.9\text{ kg/ha}}$$

**Worked Example 2 (Complex + Straight Combination — DAP + Urea + MOP!):** *Recommended dose for rice is `120 : 60 : 40` kg/ha of $\text{N} : \text{P}_2\text{O}_5 : \text{K}_2\text{O}$ using DAP (`18-46-0`), Urea (`46-0-0`), and MOP (`0-0-60`). Calculate exact bags!*
- **Step 1 (Always satisfy Phosphorus via DAP FIRST!):**
  $$\text{DAP} = \frac{100}{46} \times 60 = \mathbf{130.4\text{ kg/ha}}$$
- **Step 2 (Subtract Nitrogen already supplied by that DAP!):**
  $$\text{N from DAP} = 130.4 \times 0.18 = 23.5\text{ kg N}$$
  $$\text{Remaining N needed} = 120 - 23.5 = 96.5\text{ kg N} \implies \text{Urea} = \frac{100}{46} \times 96.5 = \mathbf{209.8\text{ kg/ha}}$$
- **Step 3 (Potash via MOP):**
  $$\text{MOP} = \frac{100}{60} \times 40 = \mathbf{66.7\text{ kg/ha}}$$
- **Exam Trap:** Never forget to subtract the $18\%\text{ N}$ coming from DAP before computing Urea—forgetting Step 2 is the #1 mistake in ICAR fertilizer numericals!

##### 4. Problem Soils — Exact Thresholds & Chemical Reclamation Pathways
- **Acid Soils ($\text{pH} < 6.5$, humid high-rainfall zones — Kerala, NE India, Jharkhand, Odisha):** Excess $\text{H}^+$, $\text{Al}^{3+}$, and $\text{Mn}^{2+}$ toxicity; phosphorus gets fixed as insoluble iron/aluminium phosphates! **Cure:** Apply **Agricultural Lime** ($\text{CaCO}_3$), Dolomite ($\text{CaMg(CO}_3)_2$), or Basic Slag; grow acid-tolerant crops (tea, potato, rice, pineapple, coffee).
- **Saline Soils ($\text{pH} < 8.5,\ \text{EC} > 4\text{ dS/m},\ \text{ESP} < 15\%$, *Solonchak / White Alkali*):** Excess neutral soluble salts ($\text{NaCl, Na}_2\text{SO}_4$) create **osmotic (physiological) drought**—roots cannot pull water even when soil looks wet! **Cure:** **Leaching with good-quality water + subsurface drainage** + scraping surface salt crust + ridge-furrow planting (sow on side slope of ridge, not top where salts wick up!). **NO gypsum required!**
- **Sodic / Alkali Soils ($\text{pH} > 8.5,\ \text{EC} < 4\text{ dS/m},\ \text{ESP} > 15\%$, *Solonetz / Black Alkali / Usar*):** Excess exchangeable $\text{Na}^+$ disperses clay particles, destroying soil structure, making soil puddled, impermeable, and black (dissolved humus coating). **Cure (CSSRI Karnal Protocol):** Apply **Gypsum ($\text{CaSO}_4\cdot 2\text{H}_2\text{O}$)** — divalent $\text{Ca}^{2+}$ kicks $\text{Na}^+$ off the clay colloid to form leachable $\text{Na}_2\text{SO}_4$ — followed by heavy leaching, **Dhaincha (*Sesbania aculeata*) green manuring**, and salt-tolerant rice (*CSR-30, CSR-36*) / wheat (*KRL-210*)! In calcareous sodic soils, **Iron Pyrites ($\text{FeS}_2$)** oxidize to $\text{H}_2\text{SO}_4$, which dissolves native $\text{CaCO}_3$ to supply $\text{Ca}^{2+}$!
""",
}
