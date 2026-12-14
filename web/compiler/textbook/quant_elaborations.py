"""SSC-level elaborations and additional practice for Quantitative Aptitude."""

from typing import Any, Dict, List


QUANT_ELABORATIONS: Dict[str, str] = {
    "P03.T01.S01": r"""
Numbers become much easier when you connect each rule to a small calculation. **Whole numbers** are $0,1,2,3,\ldots$; natural numbers usually begin at $1$. In decimals, align the decimal points before adding or subtracting. To compare fractions, use a common denominator or cross-multiply positive values: $\frac{a}{b}>\frac{c}{d}$ exactly when $ad>bc$.

**Divisibility tests save time.** A number is divisible by $2$ if its last digit is even, by $5$ if it ends in $0$ or $5$, and by $10$ if it ends in $0$. For $3$ or $9$, the digit sum must be divisible by $3$ or $9$. For $4$, inspect the last two digits; for $8$, inspect the last three. For $11$, the difference between alternate digit sums must be $0$ or a multiple of $11$.

The **unit digits** of powers repeat. For example, powers of $7$ end in $7,9,3,1$, a cycle of length $4$. Divide the exponent by $4$ and use the remainder; remainder $0$ means the last entry in the cycle. For division, $N=dq+r$, where $0\leq r<d$. If $a$ and $b$ leave the same remainder on division by $d$, their difference is divisible by $d$.

The **HCF** is the greatest common divisor, while the **LCM** is the smallest common multiple. For two positive integers, $\text{HCF}\times\text{LCM}=a\times b$. In prime factorisation, use the lowest prime powers for HCF and the highest for LCM. Fractions use $\text{HCF of fractions}=\frac{\text{HCF of numerators}}{\text{LCM of denominators}}$, with the reverse pattern for LCM.

**Example 1 — Foundation:** Find the HCF and LCM of $36$ and $84$.

1. Factorise: $36=2^2\times3^2$ and $84=2^2\times3\times7$.
2. Lowest powers give HCF $=2^2\times3=12$.
3. Highest powers give LCM $=2^2\times3^2\times7=252$.
4. Check: $12\times252=3024=36\times84$.

**Example 2 — Unit digit and remainder:** Find the unit digit of $7^{103}$ and the remainder when it is divided by $5$.

1. $103=4\times25+3$, so the unit digit is the third in $7,9,3,1$, namely $3$.
2. Modulo $5$, $7\equiv2$, and $2^4\equiv1$.
3. Thus $7^{103}\equiv2^{103}\equiv2^{4\times25+3}\equiv2^3\equiv3\pmod5$.
4. The requested unit digit and remainder are both $3$.

**Example 3 — Decimal and fraction:** Evaluate $2.75+\frac{3}{8}-\frac{1}{4}$.

1. Convert $2.75$ to $\frac{11}{4}$.
2. Use denominator $8$: $\frac{11}{4}+\frac38-\frac14=\frac{22+3-2}{8}$.
3. The result is $\frac{23}{8}=2.875$.

**Example 4 — SSC level:** Find the smallest number which leaves remainder $5$ when divided by $12,18$ or $24$.

1. The number minus $5$ must be a common multiple of all three divisors.
2. $\text{LCM}(12,18,24)=72$.
3. The smallest positive required number is $72+5=77$.
4. Check: division by $12,18,24$ leaves $5$ each time.

**Common mistake to avoid:** Do not add the common remainder before taking the LCM. First subtract it, find the LCM, and then add it back.
""",
    "P03.T01.S02": r"""
A percentage is a fraction with denominator $100$. Learn the common equivalents: $50\%=\frac12$, $25\%=\frac14$, $20\%=\frac15$, $12.5\%=\frac18$, $10\%=\frac1{10}$, and $5\%=\frac1{20}$. These make mental calculation quick. Always identify the **base**: “A is $20\%$ more than B” uses B as base.

For successive changes of $a\%$ and $b\%$, the net percentage change is $a+b+\frac{ab}{100}$, using negative signs for decreases. If price rises by $p\%$ and expenditure must stay fixed, consumption falls by $\frac{p}{100+p}\times100\%$. If price falls by $p\%$, consumption may rise by $\frac{p}{100-p}\times100\%$.

In an election, valid votes equal total votes minus invalid votes. For population, repeated growth gives $P_n=P_0(1+\frac{r}{100})^n$; use a minus sign for decline. In a two-set Venn diagram, $n(A\cup B)=n(A)+n(B)-n(A\cap B)$. “Only A” is $n(A)-n(A\cap B)$.

**Example 1 — Fraction equivalent:** A student scores $37.5\%$ of $640$ marks. Find the score.

1. $37.5\%=25\%+12.5\%=\frac14+\frac18=\frac38$.
2. Multiply: $\frac38\times640=240$.
3. The student scores $240$ marks.

**Example 2 — Successive change and consumption:** The price of sugar rises by $20\%$ and then by $25\%$. Find the net rise. Also find the consumption reduction after only the first rise if spending stays unchanged.

1. The two multiplying factors are $1.20$ and $1.25$.
2. Their product is $1.50$, so the net rise is $50\%$.
3. Equivalently, $20+25+\frac{20\times25}{100}=50\%$.
4. After the first rise, consumption must fall by $\frac{20}{120}\times100=16\frac23\%$.

**Example 3 — Election:** In an election, $10\%$ of $50{,}000$ votes are invalid. The winner receives $60\%$ of the valid votes. Find the winner’s and loser’s votes, assuming two candidates.

1. Valid votes $=90\%\times50{,}000=45{,}000$.
2. Winner receives $0.60\times45{,}000=27{,}000$.
3. Loser receives $45{,}000-27{,}000=18{,}000$.
4. The winning margin is $9{,}000$ votes.

**Example 4 — Population and Venn diagram:** A town’s population grows from $20{,}000$ at $5\%$ annually. Find it after two years. Separately, among $100$ students, $55$ like cricket, $40$ like football, and $20$ like both. Find those who like neither.

1. Population after two years $=20{,}000(1.05)^2=22{,}050$.
2. For the Venn diagram, students liking at least one sport $=55+40-20=75$.
3. Students liking neither $=100-75=25$.

For reverse percentage questions, convert the final percentage back to a multiplier. If a price after a $15\%$ reduction is Rs. $680$, it represents $85\%$ of the original, so the original is $680/0.85=800$. Similarly, when a candidate needs $40\%$ to pass and falls short by $20$ marks, first obtain the pass mark from the given score before finding the total. In Venn questions, begin with the overlap because it belongs to both circles; only then fill “only A” and “only B”. This order prevents counting the intersection twice.

**Common mistake to avoid:** A $20\%$ rise followed by a $20\%$ fall does not restore the original value; it gives $1.2\times0.8=0.96$, a $4\%$ fall.
""",
    "P03.T01.S03": r"""
A **ratio** compares quantities of the same kind and has no unit. Write $a:b$ as $\frac ab$, and simplify by dividing both terms by their HCF. A **proportion** states that two ratios are equal: $a:b=c:d$, which gives $ad=bc$.

To combine $A:B$ and $B:C$, make the B terms equal. If $A:B=2:3$ and $B:C=4:5$, multiply the first ratio by $4$ and the second by $3$, obtaining $A:B:C=8:12:15$. For proportionals, the **mean proportional** between $a$ and $b$ is $\sqrt{ab}$; the **third proportional** to $a,b$ is $\frac{b^2}{a}$; the **fourth proportional** to $a,b,c$ is $\frac{bc}{a}$.

For coin problems, assign numbers of coins through the given ratio, then multiply each number by its denomination to compare values. For income and expenditure, savings equal income minus expenditure; do not confuse an income ratio with a savings ratio. In age problems, translate “after $n$ years” by adding $n$ to every present age.

**Example 1 — Distribution:** Divide Rs. $840$ between A and B in the ratio $3:4$.

1. There are $3+4=7$ equal ratio parts.
2. One part is $840\div7=120$.
3. A receives $3\times120=\text{Rs. }360$.
4. B receives $4\times120=\text{Rs. }480$; their sum is Rs. $840$.

**Example 2 — Proportionals:** Find the mean proportional between $8$ and $18$, the third proportional to $6$ and $12$, and the fourth proportional to $3,5,12$.

1. Mean proportional $=\sqrt{8\times18}=\sqrt{144}=12$.
2. Third proportional $=\frac{12^2}{6}=24$.
3. Fourth proportional $=\frac{5\times12}{3}=20$.
4. Notice that each result satisfies the original proportion.

**Example 3 — Coins:** A bag contains Re. $1$, Rs. $2$ and Rs. $5$ coins in the ratio $3:4:2$. Their total value is Rs. $420$. How many coins of each kind are there?

1. Let the numbers be $3x,4x,2x$.
2. Their values are $3x,8x,10x$ rupees respectively.
3. Thus $21x=420$, so $x=20$.
4. The numbers are $60,80,40$, and the value check is $60+160+200=420$.

**Example 4 — Income, expenditure and ages:** A and B earn in the ratio $5:4$ and spend in the ratio $3:2$. Each saves Rs. $6{,}000$. Find their incomes. Also, if a father and son are presently $42$ and $12$ years old, when will the father be twice as old as the son?

1. Let incomes be $5x,4x$ and expenditures be $3y,2y$.
2. Savings give $5x-3y=6000$ and $4x-2y=6000$.
3. From the second, $y=2x-3000$; substitution gives $x=3000$ and $y=3000$.
4. Incomes are Rs. $15{,}000$ and Rs. $12{,}000$.
5. After $t$ years, $42+t=2(12+t)$, so $t=18$.

**Common mistake to avoid:** When adding or subtracting the same amount from both terms of a ratio, the ratio does not stay unchanged; only multiplication or division by the same nonzero number preserves it.
""",
    "P03.T01.S04": r"""
A square root reverses squaring: $\sqrt{x}=a$ means $a^2=x$, with $a\geq0$ for the principal root. A cube root reverses cubing and may be negative: $\sqrt[3]{-27}=-3$. Memorising squares through $30^2$ and cubes through $15^3$ makes estimates quick. For $\sqrt{N}$, factorise $N$ and bring paired factors outside; for $\sqrt[3]{N}$, bring out triples.

An **average** is $\frac{\text{sum of observations}}{\text{number of observations}}$. A weighted average gives each group its proper importance: $\bar x=\frac{n_1\bar x_1+n_2\bar x_2}{n_1+n_2}$. It does not generally equal the simple average of the two group averages.

For replacement, use $\text{new sum}=\text{old sum}-\text{value removed}+\text{value added}$. If a wrong entry is corrected, add the signed correction to the total. For $n$ consecutive integers, the average equals the middle value when $n$ is odd and the mean of the two middle values when $n$ is even; it is always $\frac{\text{first}+\text{last}}{2}$.

**Example 1 — Roots:** Simplify $\sqrt{576}$ and $\sqrt[3]{3375}$.

1. $576=24^2$, so $\sqrt{576}=24$.
2. Factor $3375=15\times15\times15$.
3. Therefore $\sqrt[3]{3375}=15$.
4. Verify by reversing: $24^2=576$ and $15^3=3375$.

**Example 2 — Weighted average:** A class has $20$ boys with average marks $60$ and $30$ girls with average marks $70$. Find the class average.

1. Boys contribute $20\times60=1200$ marks.
2. Girls contribute $30\times70=2100$ marks.
3. Total marks $=3300$ and total students $=50$.
4. Class average $=3300/50=66$, not $65$.

**Example 3 — Replacement:** The average age of $11$ players rises by $2$ months when a player aged $24$ years is replaced. Find the new player’s age.

1. Total increase $=11\times2=22$ months.
2. The newcomer must be $22$ months older than the player replaced.
3. Thus new age $=24$ years $+1$ year $10$ months $=25$ years $10$ months.
4. Check that replacing an older player increases the group total by exactly this difference.

**Example 4 — Wrong entry and consecutive numbers:** The calculated average of $10$ observations is $35$, but an entry $48$ was wrongly read as $84$. Find the correct average. Then find the average and first term of seven consecutive integers whose sum is $161$.

1. The total was overstated by $84-48=36$.
2. Correct total $=10\times35-36=314$.
3. Correct average $=314/10=31.4$.
4. For the consecutive integers, average $=161/7=23$, the middle term.
5. The seven terms are $20,21,\ldots,26$, so the first is $20$.

For roots that are not perfect powers, estimate between neighbouring integers before simplifying. Since $25<30<36$, $\sqrt{30}$ lies between $5$ and $6$; this catches impossible answers quickly. For average questions involving one added observation, use $\text{new value}=\text{old average}+n(\text{increase in average})$ when the new group has $n$ observations. If a member leaves instead, track whether the group total and group size both decrease. A weighted average must lie between the smallest and largest group averages, which provides another quick validity check.

**Common mistake to avoid:** In a replacement question, multiply the average change by the **entire** number of observations, not by the number replaced.
""",

    "P03.T01.S05": r"""
Interest is the price paid for using money. With **simple interest (SI)**, interest is calculated on the original principal throughout: $\text{SI}=\frac{Prt}{100}$, where $P$ is principal, $r$ is annual percentage rate, and $t$ is time in years. Amount $A=P+\text{SI}$.

With **compound interest (CI)**, each period’s interest joins the principal. Annually, $A=P(1+\frac r{100})^t$ and $\text{CI}=A-P$. For half-yearly compounding, use rate $r/2$ and time $2t$; for quarterly compounding, use rate $r/4$ and time $4t$. The unit of rate and the number of periods must agree.

For two years at annual rate $r$, $\text{CI}-\text{SI}=P(\frac r{100})^2$. For three years, the difference is $P(\frac r{100})^2(3+\frac r{100})$. These formulas apply when both interests use the same principal, rate and time. Under annual compounding, exact doubling time satisfies $2=(1+\frac r{100})^t$; the approximation $t\approx72/r$ is useful for estimates, not exact answers.

For a loan repaid in two equal annual instalments of Rs. $x$, the present value equation is $P=\frac{x}{1+i}+\frac{x}{(1+i)^2}$, where $i=r/100$.

**Example 1 — Simple interest:** Find SI and amount on Rs. $8{,}000$ at $7.5\%$ per year for $3$ years.

1. $\text{SI}=\frac{8000\times7.5\times3}{100}=1800$.
2. Amount $=8000+1800=\text{Rs. }9800$.
3. The interest each year is Rs. $600$, so three years give Rs. $1800$.

**Example 2 — Compounding frequency:** Find the amount on Rs. $10{,}000$ at $12\%$ per annum for one year, compounded half-yearly and quarterly.

1. Half-yearly: rate per period is $6\%$, and there are $2$ periods.
2. $A=10000(1.06)^2=\text{Rs. }11236$.
3. Quarterly: rate per period is $3\%$, with $4$ periods.
4. $A=10000(1.03)^4\approx\text{Rs. }11255.09$.
5. More frequent compounding gives slightly more interest here.

**Example 3 — CI–SI differences and doubling:** The CI–SI difference on Rs. $5{,}000$ for two years is Rs. $20$. Find the annual rate and approximate doubling time.

1. $20=5000(\frac r{100})^2$.
2. $(\frac r{100})^2=0.004$, so $\frac r{100}=0.02$ and $r=2\%$.
3. Approximate doubling time $=72/2=36$ years.
4. The exact expression is $t=\frac{\ln2}{\ln1.02}\approx35.0$ years; the rule of $72$ is only an estimate.

For a three-year difference at $10\%$, the multiplying bracket is $3+0.10=3.10$, showing why the three-year difference is not three times the two-year difference.

**Example 4 — Instalments:** A loan of Rs. $2{,}100$ is repaid in two equal annual instalments at $5\%$ compound interest. Find each instalment.

1. Let each instalment be Rs. $x$.
2. $2100=\frac{x}{1.05}+\frac{x}{1.05^2}$.
3. Multiplying by $1.05^2$, $2100(1.1025)=x(1.05+1)$.
4. $2315.25=2.05x$, hence $x=\text{Rs. }1129.39$ approximately.

**Common mistake to avoid:** For half-yearly compounding, halve the rate **and** double the number of periods; doing only one of these gives the wrong amount.
""",
    "P03.T01.S06": r"""
Profit and loss are calculated on **cost price (CP)** unless the question states another base. $\text{Profit}=\text{SP}-\text{CP}$ and $\text{profit}\%=\frac{\text{profit}}{\text{CP}}\times100$. Thus $\text{SP}=\text{CP}(1+\frac{p}{100})$ for $p\%$ profit. A loss uses a minus sign.

**Marked price (MP)** is the displayed price. Discount is calculated on MP, so $\text{SP}=\text{MP}(1-\frac d{100})$. Successive discounts of $a\%$ and $b\%$ equal a single discount of $a+b-\frac{ab}{100}\%$; multiplying the remaining-price factors is usually safest.

When two articles have the same SP, one sold at $x\%$ profit and the other at $x\%$ loss, there is always an overall loss of $\frac{x^2}{100}\%$. This happens because the loss-making article has the higher CP.

A dishonest trader who charges for $1000$ g but supplies $800$ g, while claiming to sell at CP, gains $\frac{1000-800}{800}\times100=25\%$. The denominator is the **actual quantity supplied**. Any additional markup or discount must be included through the full money calculation.

**Example 1 — Basic profit:** A chair is bought for Rs. $1{,}200$ and sold at $15\%$ profit. Find SP.

1. Profit $=15\%\times1200=180$.
2. $\text{SP}=1200+180=\text{Rs. }1380$.
3. Directly, $\text{SP}=1200\times1.15=\text{Rs. }1380$.

**Example 2 — Marked price and successive discounts:** An article costs Rs. $800$. The trader marks it $50\%$ above CP and allows $20\%$ discount. Find SP and profit percentage. Also compare successive discounts of $20\%$ and $10\%$ with a single $30\%$ discount.

1. $\text{MP}=800\times1.50=1200$.
2. $\text{SP}=1200\times0.80=960$.
3. Profit percentage $=\frac{960-800}{800}\times100=20\%$.
4. Successive discounts leave $0.8\times0.9=0.72$ of MP, equivalent to $28\%$ off. Thus a single $30\%$ discount gives the lower price.

**Example 3 — Same selling price:** Two watches are sold for Rs. $990$ each, one at $10\%$ profit and the other at $10\%$ loss. Find the overall result.

1. First CP $=990/1.10=900$.
2. Second CP $=990/0.90=1100$.
3. Total CP $=2000$ and total SP $=1980$.
4. Loss $=20$, so loss percentage $=20/2000\times100=1\%$, agreeing with $10^2/100$.

**Example 4 — False weight:** A shopkeeper claims to sell sugar at CP but uses an $800$ g weight as $1$ kg. Find the real profit percentage.

1. The customer pays for $1000$ g but receives $800$ g.
2. If CP of $1000$ g is Rs. $100$, the trader receives Rs. $100$ for goods costing Rs. $80$.
3. Profit percentage $=\frac{20}{80}\times100=25\%$.
4. The profit is on actual CP, not on the money received.

When MP and gain are both required, link them in one chain: $\text{CP}\rightarrow\text{MP}\rightarrow\text{SP}$. For example, if CP is Rs. $500$, markup is $40\%$ and discount is $10\%$, then MP is Rs. $700$ and SP is Rs. $630$. Profit is Rs. $130$, which is $26\%$ of CP. If the SP is already known, divide by the appropriate multiplying factor instead of subtracting a percentage of SP.

**Common mistake to avoid:** Do not apply a discount to CP. Discount acts on marked price, while profit or loss is usually calculated on CP.
""",
    "P03.T01.S07": r"""
A partnership divides profit according to contributions and the agreed contract. In **simple partnership**, all capitals remain invested for the same period, so profit shares follow the capital ratio. If investment durations differ, it is **compound partnership**: each contribution is capital multiplied by time, and the profit ratio is $C_1t_1:C_2t_2$.

A **sleeping partner** invests money but does not manage the business. A **working partner** manages it and may receive a salary or a percentage of profit before the remaining profit is divided. Such remuneration is an agreed business expense, not an extra capital share. Losses are shared in the profit-sharing ratio unless the agreement says otherwise.

If a partner joins later, count only the months for which that partner’s money is invested. If capital is added or withdrawn midway, split the year into periods and add the capital-month contributions.

**Example 1 — Simple partnership:** A and B invest Rs. $30{,}000$ and Rs. $50{,}000$ for one year. How is a profit of Rs. $24{,}000$ divided?

1. Capital ratio $=30000:50000=3:5$.
2. Total parts $=8$, so one part is $24000/8=3000$.
3. A receives Rs. $9{,}000$ and B receives Rs. $15{,}000$.
4. The sum of both shares is Rs. $24{,}000$.

**Example 2 — Different durations:** A invests Rs. $20{,}000$ for $12$ months. B invests Rs. $30{,}000$ but joins after $3$ months. Find their profit ratio.

1. A contributes $20000\times12=240000$ capital-months.
2. B is invested for $9$ months and contributes $30000\times9=270000$.
3. Ratio $=240000:270000=8:9$.
4. In a profit of Rs. $34{,}000$, A gets $\frac8{17}\times34000=\text{Rs. }16000$ and B gets Rs. $18{,}000$.

**Example 3 — Working and sleeping partners:** A and B invest equally for the full year. A manages the firm and receives $10\%$ of the total profit as salary; the balance is shared equally. If total profit is Rs. $90{,}000$, find each partner’s total receipt.

1. A’s salary $=10\%\times90000=9000$.
2. Remaining profit $=90000-9000=81000$.
3. Each receives half: Rs. $40{,}500$.
4. A receives $40500+9000=\text{Rs. }49500$; B, the sleeping partner, receives Rs. $40{,}500$.

**Example 4 — Changing capital:** A invests Rs. $10{,}000$ for the whole year. B begins with Rs. $10{,}000$ and adds Rs. $10{,}000$ after $6$ months. Find the profit ratio.

1. A’s contribution $=10000\times12=120000$.
2. B contributes $10000\times6+20000\times6=180000$.
3. Therefore $A:B=120000:180000=2:3$.
4. The extra capital affects only the final six months, which is why B’s ratio is not simply twice A’s.

**Common mistake to avoid:** When a partner joins late or changes capital, never compare only the final capital amounts; use capital multiplied by the actual time invested.
""",
    "P03.T01.S08": r"""
A mixture combines ingredients with different prices or concentrations. The mean value must lie between the cheapest and dearest values. The **rule of alligation** gives $\frac{\text{quantity of cheaper}}{\text{quantity of dearer}}=\frac{\text{dearer value}-\text{mean}}{\text{mean}-\text{cheaper value}}$. The differences are placed diagonally.

For solutions, work with the amount of pure substance. If solution A has concentration $a\%$ and solution B has $b\%$, the mixed concentration is $\frac{aA+bB}{A+B}$, where $A,B$ denote quantities. Adding water does not change the amount of solute, so the concentration falls.

If a vessel of capacity $V$ initially contains pure liquid and $x$ units are repeatedly withdrawn and replaced by water, after $n$ operations the pure liquid remaining is $V(1-\frac{x}{V})^n$. Each operation must use the same $x$, and the withdrawn liquid must be well mixed.

**Example 1 — Basic alligation:** Rice at Rs. $40$ per kg is mixed with rice at Rs. $60$ per kg to obtain rice worth Rs. $48$ per kg. Find the ratio.

1. Dearer-minus-mean $=60-48=12$.
2. Mean-minus-cheaper $=48-40=8$.
3. Cheaper:dearer $=12:8=3:2$.
4. Check: $(3\times40+2\times60)/5=48$.

**Example 2 — Mixing two solutions:** How much $20\%$ acid solution must be mixed with $30$ litres of $50\%$ acid solution to obtain a $35\%$ solution?

1. Let the required amount be $x$ litres.
2. Pure acid balance gives $0.20x+0.50(30)=0.35(x+30)$.
3. Thus $0.20x+15=0.35x+10.5$, so $0.15x=4.5$.
4. Therefore $x=30$ litres. Equal quantities are expected because $35\%$ is midway between $20\%$ and $50\%$.

**Example 3 — Adding water:** A $40$ litre mixture contains $25\%$ milk. How much water should be added to make it $20\%$ milk?

1. Milk present $=25\%\times40=10$ litres.
2. After adding $w$ litres, total volume is $40+w$, while milk remains $10$ litres.
3. $\frac{10}{40+w}=0.20$.
4. $40+w=50$, so $w=10$ litres.

**Example 4 — Repeated replacement:** A vessel holds $64$ litres of pure milk. Each time, $16$ litres are removed and replaced with water. Find the pure milk left after three operations.

1. The fraction withdrawn each time is $16/64=1/4$, so $3/4$ of the milk remains after each replacement.
2. After three operations, milk $=64(\frac34)^3$.
3. This equals $64\times\frac{27}{64}=27$ litres.
4. The final milk concentration is $27/64\times100=42.1875\%$.

Alligation also handles speed, average marks and investment returns whenever a weighted mean is required. Water is treated as price zero in a mixture of milk and water, provided the mixture is priced by its milk content. If a ratio is already known, restore actual quantities with a multiplier $k$ before balancing solute. After every mixture calculation, check that the final concentration lies between the two initial concentrations; pure water has concentration $0\%$.

**Common mistake to avoid:** In repeated replacement, multiply by the remaining fraction each time. Subtracting $x$ litres of pure milk at every step is wrong because later withdrawals contain a mixture.
""",

    "P03.T01.S09": r"""
Speed links distance and time: $\text{speed}=\frac{\text{distance}}{\text{time}}$. Keep units consistent. Since $1$ km $=1000$ m and $1$ hour $=3600$ s, $x\text{ km/h}=\frac{5x}{18}\text{ m/s}$ and $y\text{ m/s}=\frac{18y}{5}\text{ km/h}$.

For equal distances travelled at speeds $u$ and $v$, average speed is the harmonic mean $\frac{2uv}{u+v}$, not the arithmetic mean. For equal times, it is $(u+v)/2$. In general, average speed is total distance divided by total time.

A train crosses a pole by covering its own length. It crosses a platform by covering train length plus platform length. Two trains moving in opposite directions use relative speed $u+v$; in the same direction, use $|u-v|$. For boats, downstream speed $=b+s$ and upstream speed $=b-s$, where $b$ is boat speed in still water and $s$ is stream speed. Hence $b=\frac{d+u}{2}$ and $s=\frac{d-u}{2}$.

In races, “A beats B by $d$ metres” means B still has $d$ metres to cover when A finishes.

**Example 1 — Conversion and average speed:** Convert $72$ km/h to m/s. A car travels equal distances at $40$ and $60$ km/h; find its average speed.

1. $72$ km/h $=72\times5/18=20$ m/s.
2. For equal distances, average speed $=\frac{2\times40\times60}{40+60}$.
3. This gives $4800/100=48$ km/h.
4. The average is below $50$ because more time is spent at the slower speed.

**Example 2 — Pole and platform:** A $150$ m train runs at $54$ km/h. How long does it take to cross a pole and a $250$ m platform?

1. Speed $=54\times5/18=15$ m/s.
2. Pole time $=150/15=10$ seconds.
3. Platform distance $=150+250=400$ m.
4. Platform time $=400/15=26\frac23$ seconds.

**Example 3 — Trains and boats:** Two trains, $120$ m and $180$ m long, move in opposite directions at $36$ and $54$ km/h. Find their crossing time. A boat goes $30$ km downstream in $2$ hours and the same distance upstream in $3$ hours; find boat and stream speeds.

1. Train relative speed $=36+54=90$ km/h $=25$ m/s.
2. Crossing time $=(120+180)/25=12$ seconds.
3. Boat downstream speed $=30/2=15$ km/h; upstream speed $=30/3=10$ km/h.
4. Boat speed $=(15+10)/2=12.5$ km/h; stream speed $=(15-10)/2=2.5$ km/h.

**Example 4 — Race:** In a $1000$ m race, A beats B by $100$ m and B beats C by $100$ m in the same race. By how much does A beat C, assuming uniform speeds?

1. In A’s finishing time, B covers $900$ m, so $v_B/v_A=0.9$.
2. When B covers $1000$ m, C covers $900$ m, so $v_C/v_B=0.9$.
3. Therefore when A covers $1000$ m, C covers $1000\times0.9\times0.9=810$ m.
4. A beats C by $190$ m.

**Common mistake to avoid:** When a train crosses a platform or bridge, add both lengths; when it crosses a pole or a standing person, use only the train’s length.
""",
    "P03.T01.S10": r"""
In work problems, rates are added, not the times. If A completes a job in $a$ days, A’s one-day work is $1/a$. The **LCM total-work method** avoids fractions: choose total work as the LCM of the given times, then express each worker’s efficiency in units per day.

Efficiency is inversely related to completion time for the same job. If A and B take $6$ and $12$ days, their efficiency ratio is $2:1$. Wages for the same work usually follow work done, hence efficiency multiplied by days worked.

For alternate days, calculate work in complete two-day cycles and handle the remaining work separately. The men-days-hours chain rule is $\frac{M_1D_1H_1}{W_1}=\frac{M_2D_2H_2}{W_2}$ when everyone has equal efficiency and working conditions are similar.

Pipes are workers: an inlet has positive rate and an outlet or leak has negative rate. A leak emptying a filled cistern is subtracted from the combined filling rate.

**Example 1 — LCM method:** A and B can finish a job in $12$ and $18$ days. How long will they take together?

1. Let total work be $\text{LCM}(12,18)=36$ units.
2. A does $3$ units/day and B does $2$ units/day.
3. Together they do $5$ units/day.
4. Time $=36/5=7.2$ days.

**Example 2 — Alternate days:** A can do a job in $10$ days and B in $15$ days. They work on alternate days, with A starting. When is the job completed?

1. Let work be $30$ units; A does $3$ units/day and B does $2$.
2. Each two-day cycle completes $5$ units.
3. Five cycles complete $25$ units in $10$ days, leaving $5$ units.
4. On day $11$, A completes $3$, leaving $2$ for B on day $12$. B needs $2/2=1$ day.
5. Total time is $12$ days.

**Example 3 — Chain rule:** Ten workers, working $8$ hours a day, can build a wall in $15$ days. How many days will $12$ workers take, working $10$ hours a day, for an identical wall?

1. Equate worker-hours: $10\times15\times8=12\times D\times10$.
2. Left side $=1200$ worker-hours.
3. $D=1200/120=10$ days.
4. More workers and longer daily hours both reduce the required days.

**Example 4 — Pipes with a leak:** Pipe A fills a tank in $6$ hours and B in $12$ hours. A leak empties it in $24$ hours. How long do both open pipes take with the leak active?

1. Use $24$ tank-units of work.
2. A fills $4$ units/hour, B fills $2$, and the leak removes $1$.
3. Net filling rate $=4+2-1=5$ units/hour.
4. Time $=24/5=4.8$ hours, or $4$ hours $48$ minutes.

**Common mistake to avoid:** Two workers finishing a job together do not take the average of their individual times. Add their rates first, then divide total work by the combined rate.
""",
    "P03.T02.S01": r"""
Algebraic identities turn long expressions into short calculations. The central identities are $(a+b)^2=a^2+2ab+b^2$, $(a-b)^2=a^2-2ab+b^2$, and $a^2-b^2=(a-b)(a+b)$. Also, $(a+b)^3=a^3+b^3+3ab(a+b)$ and $(a-b)^3=a^3-b^3-3ab(a-b)$.

If $x+\frac1x=k$, then $x^2+\frac1{x^2}=k^2-2$ and $x^3+\frac1{x^3}=k^3-3k$. If $x-\frac1x=k$, then $x^2+\frac1{x^2}=k^2+2$. These shortcuts avoid solving for $x$ separately.

Laws of indices include $a^m\cdot a^n=a^{m+n}$, $\frac{a^m}{a^n}=a^{m-n}$, $(a^m)^n=a^{mn}$, $a^{-n}=\frac1{a^n}$, and $a^{1/n}=\sqrt[n]{a}$ for suitable positive $a$. A surd is an irrational root left in exact form. Rationalise a denominator of the form $\sqrt a+b$ by multiplying numerator and denominator by its conjugate $\sqrt a-b$.

Two further factorisations appear frequently: $a^3+b^3=(a+b)(a^2-ab+b^2)$ and $a^3-b^3=(a-b)(a^2+ab+b^2)$. The sign in the first bracket matches the sign between the cubes. To simplify $\sqrt{72}$, factor out a perfect square: $\sqrt{72}=\sqrt{36\times2}=6\sqrt2$. Like surds can then be added, so $3\sqrt2+6\sqrt2=9\sqrt2$, while $2\sqrt3$ cannot be merged with them.

Reciprocal identities can continue to higher powers. Once $s=x^2+x^{-2}$ is known, squaring again gives $x^4+x^{-4}=s^2-2$. For instance, when $x+1/x=4$, we obtain $x^2+x^{-2}=14$ and then $x^4+x^{-4}=194$. This repeated squaring is faster than expanding four times.

When simplifying nested surds such as $\sqrt{7+2\sqrt{10}}$, look for two numbers with sum $7$ and product $10$. They are $5$ and $2$, so the expression is $\sqrt{(\sqrt5+\sqrt2)^2}=\sqrt5+\sqrt2$. Always check the outer sign and principal root.

Finally, respect the domain of indices and roots. A real even root requires a non-negative radicand, while an odd root accepts negative values. Division by a variable expression also requires that expression to be non-zero. These small checks prevent invalid cancellations in SSC algebra questions.

**Example 1 — Direct identity:** Evaluate $99^2$ and $103\times97$.

1. $99^2=(100-1)^2=10000-200+1=9801$.
2. $103\times97=(100+3)(100-3)$.
3. Use difference of squares: $100^2-3^2=9991$.
4. Both calculations use expansions without ordinary long multiplication.

**Example 2 — Reciprocal shortcuts:** If $x+\frac1x=5$, find $x^2+\frac1{x^2}$ and $x^3+\frac1{x^3}$.

1. Square the given equation: $x^2+2+\frac1{x^2}=25$.
2. Therefore $x^2+\frac1{x^2}=23$.
3. Use $x^3+\frac1{x^3}=(x+\frac1x)^3-3(x+\frac1x)$.
4. The second value is $5^3-3\times5=125-15=110$.

**Example 3 — Indices and cubic identity:** Simplify $\frac{2^7\times2^{-3}}{(2^2)^2}$, then evaluate $a^3+b^3$ if $a+b=7$ and $ab=10$.

1. The numerator is $2^{7-3}=2^4$.
2. The denominator is $2^4$, so the expression equals $1$.
3. $a^3+b^3=(a+b)^3-3ab(a+b)$.
4. Thus the value is $7^3-3(10)(7)=343-210=133$.

**Example 4 — Rationalisation:** Rationalise and simplify $\frac{5}{\sqrt7-\sqrt2}$.

1. Multiply numerator and denominator by $\sqrt7+\sqrt2$.
2. The denominator becomes $(\sqrt7)^2-(\sqrt2)^2=7-2=5$.
3. The expression becomes $\frac{5(\sqrt7+\sqrt2)}5$.
4. The simplified answer is $\sqrt7+\sqrt2$.

A reliable approach is to inspect the expression before expanding anything. Match its powers and signs to an identity, write the identity once, and substitute the known values as a group. After rationalisation, check that no root remains in the denominator; after using indices, check whether the bases were actually equal. Exact surd answers are preferable unless decimal approximation is requested.

**Common mistake to avoid:** $(a+b)^2$ is not $a^2+b^2$; the middle term $2ab$ is essential, and the same care is needed with cubic expansions.
""",
    "P03.T02.S02": r"""
A linear equation in two variables, $ax+by=c$, has a straight-line graph when $a$ and $b$ are not both zero. In **slope-intercept form**, $y=mx+c$, $m$ is slope and $c$ is the $y$-intercept. The slope measures vertical change per unit horizontal change: $m=\frac{y_2-y_1}{x_2-x_1}$ for $x_1\ne x_2$.

For two equations $a_1x+b_1y=c_1$ and $a_2x+b_2y=c_2$, compare ratios. If $\frac{a_1}{a_2}\ne\frac{b_1}{b_2}$, lines intersect once and there is a unique solution. If $\frac{a_1}{a_2}=\frac{b_1}{b_2}\ne\frac{c_1}{c_2}$, lines are distinct parallels and there is no solution. If all three ratios are equal, the lines coincide and there are infinitely many solutions.

To find intercepts, put $x=0$ for the $y$-intercept and $y=0$ for the $x$-intercept. A line cutting both axes can form a right triangle with them; its area is $\frac12|\text{x-intercept}\times\text{y-intercept}|$.

The sign of slope describes direction: a positive slope rises from left to right, while a negative slope falls. A horizontal line has equation $y=k$ and slope $0$; a vertical line has equation $x=k$ and undefined slope, so it cannot be written with a finite $m$ in $y=mx+c$. Parallel distinct lines have equal slopes. For perpendicular non-vertical lines, the product of slopes is $-1$.

To sketch a line efficiently, plot its two intercepts and join them. If it passes through the origin, both intercepts coincide, so choose a second value of $x$. A graph gives a visual solution, but algebra gives exact coordinates when intersections involve fractions.

**Example 1 — Slope and intercepts:** Write $2x+3y=12$ in slope-intercept form and find its intercepts.

1. $3y=-2x+12$, so $y=-\frac23x+4$.
2. Slope is $-2/3$ and $y$-intercept is $4$.
3. Putting $y=0$ gives $2x=12$, hence $x=6$.
4. The line meets the axes at $(6,0)$ and $(0,4)$.

**Example 2 — Unique solution:** Solve $x+y=7$ and $x-y=1$.

1. Add the equations: $2x=8$, so $x=4$.
2. Substitute into $x+y=7$: $y=3$.
3. The solution is $(4,3)$.
4. The lines have slopes $-1$ and $1$, so a single intersection is expected.

**Example 3 — No and infinite solutions:** Classify $2x+3y=6$ with $4x+6y=12$, and then with $4x+6y=18$.

1. For the first pair, $\frac24=\frac36=\frac6{12}=\frac12$.
2. All ratios match, so the equations represent one line and have infinitely many solutions.
3. For the second pair, $\frac24=\frac36=\frac12$, but $\frac6{18}=\frac13$.
4. These are distinct parallel lines and have no solution.

**Example 4 — Area bounded by a line and axes:** Find the area enclosed by $3x+4y=24$ and the coordinate axes.

1. Put $y=0$: $x=8$.
2. Put $x=0$: $y=6$.
3. The intercepts are perpendicular base and height of the triangle.
4. Area $=\frac12\times8\times6=24$ square units.

For two lines together, find their intersection and the relevant intercepts before deciding which triangle or quadrilateral the question means.

**Common mistake to avoid:** Do not read $c$ from $ax+by=c$ as the $y$-intercept; first isolate $y$, and remember that the intercept is the point $(0,c)$ in $y=mx+c$.
""",

    "P03.T03.S01": r"""
The angles of every triangle sum to $180^\circ$. An **exterior angle** equals the sum of the two opposite interior angles. In a right triangle, $a^2+b^2=c^2$, where $c$ is the hypotenuse. Useful Pythagorean triplets include $(3,4,5)$, $(5,12,13)$, $(8,15,17)$ and $(7,24,25)$, along with their multiples.

A median joins a vertex to the midpoint of the opposite side. All three medians meet at the **centroid**, which divides each median in the ratio $2:1$, measured from the vertex. The **incentre** is the meeting point of internal angle bisectors and is the centre of the incircle; its perpendicular distance from each side is the inradius $r$. It always lies inside the triangle.

The **circumcentre** is the meeting point of perpendicular bisectors of sides. It is equidistant from all vertices, and that distance is the circumradius $R$. For an acute triangle it lies inside, for a right triangle at the hypotenuse midpoint, and for an obtuse triangle outside. The **orthocentre** is the intersection of altitudes; in a right triangle, it is the right-angled vertex. Like the circumcentre, it lies inside for an acute triangle and outside for an obtuse triangle. An altitude is always perpendicular to the opposite side, even when it falls on an extension of that side.

To distinguish the four centres, connect each to its defining lines: medians for centroid, angle bisectors for incentre, perpendicular bisectors for circumcentre, and altitudes for orthocentre. Only the centroid must divide its defining segment in the familiar $2:1$ ratio.

**Example 1 — Angles:** Two angles of a triangle are $48^\circ$ and $67^\circ$. Find the third angle and the exterior angle adjacent to it.

1. Third angle $=180-48-67=65^\circ$.
2. Its adjacent exterior angle $=180-65=115^\circ$.
3. Check using the exterior-angle rule: $48+67=115^\circ$.

**Example 2 — Pythagoras:** Find the diagonal of a rectangle $9$ cm by $12$ cm. Then test whether $20,21,29$ can be sides of a right triangle.

1. Diagonal $=\sqrt{9^2+12^2}=\sqrt{225}=15$ cm.
2. The sides $9,12,15$ are three times the triplet $3,4,5$.
3. For $20,21,29$, compare $20^2+21^2=400+441=841$ with $29^2=841$.
4. Since $a^2+b^2=c^2$ holds, it is a right triangle.

**Example 3 — Centroid:** In triangle ABC, median AD is $18$ cm long and centroid G lies on it. Find AG and GD.

1. Centroid divides the median as $AG:GD=2:1$.
2. Total parts $=3$, so one part $=18/3=6$ cm.
3. $AG=12$ cm and $GD=6$ cm.
4. The larger portion is beside the vertex A.

**Example 4 — Centres in a right triangle:** A right triangle has legs $6$ cm and $8$ cm. Find its circumradius and inradius.

1. Hypotenuse $=\sqrt{36+64}=10$ cm.
2. Circumcentre is the hypotenuse midpoint, so $R=10/2=5$ cm.
3. Area $=\frac12(6)(8)=24$, and semiperimeter $s=(6+8+10)/2=12$.
4. Using area $=rs$, $r=24/12=2$ cm.

**Common mistake to avoid:** The centroid’s $2:1$ division applies to a **median**, not to every segment inside a triangle; count two parts from the vertex and one from the midpoint.
""",
    "P03.T03.S02": r"""
Congruent triangles have exactly the same shape and size; similar triangles have the same shape but may differ in size. The standard congruence tests are **SSS** (three corresponding sides equal), **SAS** (two sides and the included angle equal), **ASA** (two angles and the included side equal), and **RHS** for right triangles (right angle, hypotenuse and one side equal). AAS also works because the third angle is then fixed. SSA is generally not sufficient.

For similarity, **AA** is enough: two equal corresponding angles force the third pair to be equal. Corresponding sides are proportional, so $\frac{AB}{DE}=\frac{BC}{EF}=\frac{CA}{FD}=k$. Corresponding heights, medians and perimeters have the same ratio $k$, but areas have ratio $k^2$. SSS and SAS also give similarity tests: respectively, all three side ratios are equal, or two side ratios are equal with the included angles equal.

Correct correspondence is essential. In $\triangle ABC\sim\triangle DEF$, A corresponds to D, B to E and C to F. Match equal angles first and then place opposite sides against each other. For an area scale of $k^2$, take a positive square root to recover the length scale; never divide the area ratio by two.

The **Basic Proportionality Theorem (BPT)**, also called Thales’ theorem, says that a line parallel to one side of a triangle divides the other two sides proportionally. In triangle ABC, if $DE\parallel BC$ with D on AB and E on AC, then $\frac{AD}{DB}=\frac{AE}{EC}$ and $\frac{AD}{AB}=\frac{AE}{AC}=\frac{DE}{BC}$.

**Example 1 — Congruence:** Two right triangles have hypotenuses $13$ cm and one corresponding leg $5$ cm each. Are they congruent? Find the other leg.

1. RHS applies because right angle, hypotenuse and one leg match.
2. Therefore the triangles are congruent.
3. Other leg $=\sqrt{13^2-5^2}=\sqrt{169-25}=12$ cm.
4. Both triangles consequently have sides $5,12,13$.

**Example 2 — AA similarity:** Triangles ABC and DEF are similar with $AB=6$, $BC=9$, $DE=4$. Find EF and the ratio of their areas.

1. Side scale from ABC to DEF is $DE/AB=4/6=2/3$.
2. $EF=9\times2/3=6$.
3. Area ratio $\frac{[DEF]}{[ABC]}=(2/3)^2=4/9$.
4. Thus $[ABC]:[DEF]=9:4$, not $3:2$.

**Example 3 — BPT:** In triangle ABC, $DE\parallel BC$. If $AD=3$, $DB=6$, $AE=4$ and $DE=5$, find EC and BC.

1. BPT gives $AD/DB=AE/EC$, so $3/6=4/EC$.
2. $3EC=24$, hence $EC=8$.
3. Whole side $AB=9$, so the small-to-large triangle ratio is $AD/AB=3/9=1/3$.
4. Therefore $DE/BC=1/3$, giving $BC=15$.

**Example 4 — Areas and perimeter:** Two similar triangles have areas $49$ and $100$ cm². Find the ratio of corresponding sides and perimeters.

1. Area ratio $=49:100$.
2. Side ratio $=\sqrt{49/100}=7/10$.
3. Perimeter ratio equals side ratio, so it is also $7:10$.
4. If the smaller perimeter is $28$ cm, the larger is $28\times10/7=40$ cm.

**Common mistake to avoid:** In SAS, the equal angle must be **between** the two named sides; two sides and a non-included angle can produce two different triangles.
""",
    "P03.T03.S03": r"""
A chord joins two points on a circle. The perpendicular from the centre to a chord bisects it; conversely, the line from the centre to a chord’s midpoint is perpendicular to it. Equal chords are equidistant from the centre and subtend equal central angles.

The angle subtended by an arc at the centre is twice the angle subtended at any point on the remaining circumference: central angle $=2\times$ inscribed angle on the same arc. Angles in the same segment are equal. The angle in a semicircle is $90^\circ$. Opposite angles of a cyclic quadrilateral sum to $180^\circ$, and an exterior angle equals the opposite interior angle.

A tangent touches a circle at one point and is perpendicular to the radius there. Tangents drawn from the same external point are equal in length. If $OP=d$ and radius $=r$, tangent length $=\sqrt{d^2-r^2}$. The **alternate segment theorem** states that the angle between a tangent and a chord through the contact point equals the angle made by that chord in the alternate segment.

**Example 1 — Chord bisection:** A chord of length $16$ cm lies in a circle of radius $10$ cm. Find its distance from the centre.

1. The perpendicular from the centre bisects the chord into $8$ cm parts.
2. Radius, half-chord and distance $d$ form a right triangle.
3. $d=\sqrt{10^2-8^2}=\sqrt{36}=6$ cm.
4. Check that $6^2+8^2=10^2$.

**Example 2 — Central and inscribed angles:** Arc AB subtends $100^\circ$ at the centre. Find an angle ACB on the remaining circumference. If AC is a diameter in another circle, find angle ABC.

1. By the central-angle theorem, $\angle ACB=100/2=50^\circ$.
2. If AC is a diameter, arc AC is a semicircle.
3. Therefore $\angle ABC=90^\circ$.
4. These results use the same arc relationship in different forms.

**Example 3 — Cyclic quadrilateral:** In cyclic quadrilateral ABCD, $\angle A=72^\circ$ and $\angle B=105^\circ$. Find $\angle C$ and $\angle D$.

1. Opposite angles A and C are supplementary.
2. $\angle C=180-72=108^\circ$.
3. Opposite angles B and D are supplementary.
4. $\angle D=180-105=75^\circ$; total is $360^\circ$.

**Example 4 — Tangents and alternate segment:** From point P outside a circle of radius $6$ cm, $OP=10$ cm. Find both tangent lengths. If tangent PT and chord TA make an angle of $35^\circ$, what angle does TA subtend in the alternate segment?

1. Radius OT is perpendicular to tangent PT.
2. $PT=\sqrt{OP^2-OT^2}=\sqrt{100-36}=8$ cm.
3. The other tangent from P is also $8$ cm.
4. By the alternate segment theorem, the required angle is $35^\circ$.

**Common mistake to avoid:** Opposite angles, rather than adjacent angles, are supplementary in a cyclic quadrilateral; adjacent angles already share a side and need not sum to $180^\circ$.
""",

    "P03.T03.S04": r"""
Begin mensuration by identifying whether a question asks for length, perimeter or area. A rectangle has area $lb$, perimeter $2(l+b)$, and diagonal $\sqrt{l^2+b^2}$. For a square of side $a$, area $=a^2$, perimeter $=4a$, diagonal $=a\sqrt2$. A rhombus has four equal sides and area $\frac12d_1d_2$; its side is $\sqrt{(d_1/2)^2+(d_2/2)^2}$ because its diagonals bisect at right angles.

A trapezium with parallel sides $a,b$ and height $h$ has area $\frac12(a+b)h$. A parallelogram has area $bh$. For an $n$-sided polygon, interior-angle sum $=(n-2)180^\circ$, each interior angle of a regular polygon is $\frac{(n-2)180^\circ}{n}$, each exterior angle is $360^\circ/n$, and diagonals total $\frac{n(n-3)}2$.

A circle has circumference $2\pi r$ and area $\pi r^2$. A sector of angle $\theta$ degrees has area $\frac{\theta}{360}\pi r^2$ and arc length $\frac{\theta}{360}2\pi r$. When every linear dimension is multiplied by $k$, area is multiplied by $k^2$. Successive percentage changes in length and breadth give net area change $a+b+\frac{ab}{100}\%$, with signs included.

Convert all dimensions to one unit before applying a formula: $1$ m² $=10{,}000$ cm² because both length and width are converted. For a path of uniform width around a rectangle, subtract inner area from outer area; increase both length and breadth by twice the width for an outside path. A sector’s perimeter is arc length plus two radii, not arc length alone.

**Example 1 — Rectangle and rhombus:** Find the area and diagonal of a $12$ m by $5$ m rectangle. Find the side of a rhombus whose diagonals are $16$ and $30$ cm.

1. Rectangle area $=12\times5=60$ m².
2. Diagonal $=\sqrt{144+25}=13$ m.
3. Rhombus half-diagonals are $8$ and $15$ cm.
4. Side $=\sqrt{8^2+15^2}=17$ cm; its area is $\frac12(16)(30)=240$ cm².

**Example 2 — Regular polygon:** Each interior angle of a regular polygon is $150^\circ$. Find its sides and number of diagonals.

1. Exterior angle $=180-150=30^\circ$.
2. Number of sides $n=360/30=12$.
3. Diagonals $=\frac{12(12-3)}2=54$.
4. The result counts each diagonal once.

**Example 3 — Trapezium and sector:** A trapezium’s parallel sides are $14$ and $20$ cm, with height $9$ cm. Find its area. Also find the area and arc length of a $90^\circ$ sector of radius $14$ cm.

1. Trapezium area $=\frac12(14+20)9=153$ cm².
2. Sector is one quarter of a circle.
3. Sector area $=\frac14\pi(14)^2=154$ cm² using $\pi=22/7$.
4. Arc length $=\frac14(2\pi14)=22$ cm.

**Example 4 — Percentage area change:** The length of a rectangle increases by $20\%$ and breadth decreases by $10\%$. Find the percentage change in area.

1. New area factor $=1.20\times0.90=1.08$.
2. Therefore area increases by $8\%$.
3. Formula check: $20-10+\frac{20(-10)}{100}=8\%$.
4. The original dimensions are unnecessary.

**Common mistake to avoid:** A $10\%$ increase in radius produces a $21\%$ increase in circle area, because area depends on $r^2$, not merely on $r$.
""",
    "P03.T03.S05": r"""
For any prism, volume $=\text{base area}\times\text{height}$ and lateral surface area $=\text{base perimeter}\times\text{height}$; total surface area adds the two base areas. A right circular cylinder is a circular prism: $\text{CSA}=2\pi rh$, $\text{TSA}=2\pi r(h+r)$, and $V=\pi r^2h$.

For a cone, slant height $l=\sqrt{r^2+h^2}$, $\text{CSA}=\pi rl$, $\text{TSA}=\pi r(l+r)$, and $V=\frac13\pi r^2h$. The one-third factor distinguishes a cone from the cylinder with the same base and height. A pyramid similarly has $V=\frac13\times\text{base area}\times h$. Its regular right pyramid has $\text{LSA}=\frac12\times\text{base perimeter}\times l$.

Melting and recasting conserve volume when no metal is lost. A hollow cylinder has outer radius $R$, inner radius $r$, and material volume $\pi(R^2-r^2)h$.

Choose CSA when only the curved wall is painted, and TSA when both circular ends are included. An open cylindrical vessel usually has one base, giving exposed area $2\pi rh+\pi r^2$. For a prism, base perimeter determines lateral area while base area determines volume, so calculate both from the base shape before using its length. If a cone is formed from a sector, sector radius becomes slant height and arc length becomes base circumference.

**Example 1 — Cylinder and prism:** Find the volume and CSA of a cylinder with radius $7$ cm and height $10$ cm. Also find the volume of a prism whose triangular base has area $24$ cm² and length $15$ cm.

1. Cylinder volume $=\pi(7)^2(10)=1540$ cm³ using $\pi=22/7$.
2. Cylinder CSA $=2\pi(7)(10)=440$ cm².
3. Prism volume $=24\times15=360$ cm³.
4. Keep volume in cubic units and surface area in square units.

**Example 2 — Cone and pyramid:** A cone has radius $6$ cm and height $8$ cm. Find its slant height, CSA and volume.

1. Slant height $l=\sqrt{6^2+8^2}=10$ cm.
2. $\text{CSA}=\pi(6)(10)=60\pi$ cm².
3. $V=\frac13\pi(6)^2(8)=96\pi$ cm³.
4. A pyramid with the same base area and height would also have one-third of its corresponding prism’s volume.

**Example 3 — Melting and recasting:** A solid cylinder of radius $6$ cm and height $8$ cm is melted into cones of radius $2$ cm and height $6$ cm. How many cones are made?

1. Cylinder volume $=\pi(6)^2(8)=288\pi$ cm³.
2. Each cone has volume $\frac13\pi(2)^2(6)=8\pi$ cm³.
3. Number $=288\pi/8\pi=36$.
4. The factor $\pi$ cancels, so no approximation is needed.

**Example 4 — Hollow cylinder:** A metal pipe is $10$ cm long, with outer radius $5$ cm and inner radius $4$ cm. Find the volume of metal.

1. Use the difference of outer and inner cylinder volumes.
2. $V=\pi h(R^2-r^2)=\pi(10)(25-16)$.
3. Material volume $=90\pi$ cm³.
4. Using $\pi=3.14$, this is $282.6$ cm³.

**Common mistake to avoid:** Use vertical height $h$ in volume formulas and slant height $l$ in a cone’s curved surface area; interchanging them changes the answer.
""",
    "P03.T03.S06": r"""
A cuboid has length $l$, breadth $b$ and height $h$. Its volume is $lbh$, total surface area is $2(lb+bh+hl)$, lateral surface area is $2h(l+b)$, and space diagonal is $\sqrt{l^2+b^2+h^2}$. A cube is the special case $l=b=h=a$, giving diagonal $a\sqrt3$.

A sphere has surface area $4\pi r^2$ and volume $\frac43\pi r^3$. For a solid hemisphere, curved surface area is $2\pi r^2$, but total surface area includes the flat circular face: $\text{TSA}=3\pi r^2$. Its volume is $\frac23\pi r^3$. Read carefully whether “surface area” means curved or total.

When a solid is melted and made into a new shape, total volume remains constant. The same principle applies when metal is drawn into a cylindrical wire. The radius and length may change greatly, but $\pi r^2h$ accounts for the material.

Scaling gives a useful shortcut: when every linear dimension is multiplied by $k$, surface area is multiplied by $k^2$ and volume by $k^3$. Doubling a sphere’s radius therefore makes its surface four times and its volume eight times. In capacity questions, $1$ litre $=1000$ cm³ and $1$ m³ $=1000$ litres. Cancel $\pi$ before numerical substitution whenever it appears on both sides of a recasting equation.

**Example 1 — Cuboid:** A cuboid measures $6$ cm by $4$ cm by $3$ cm. Find its diagonal, volume and TSA.

1. Diagonal $=\sqrt{6^2+4^2+3^2}=\sqrt{61}$ cm.
2. Volume $=6\times4\times3=72$ cm³.
3. TSA $=2(24+12+18)=108$ cm².
4. These are respectively linear, cubic and square units.

**Example 2 — Sphere versus hemisphere:** A solid hemisphere has radius $7$ cm. Find its CSA, TSA and volume.

1. $\text{CSA}=2\pi(7)^2=308$ cm² using $\pi=22/7$.
2. $\text{TSA}=3\pi(7)^2=462$ cm², including the circular base.
3. Volume $=\frac23\pi(7)^3=\frac{2156}{3}$ cm³, approximately $718.67$ cm³.
4. A full sphere of the same radius would have surface area $616$ cm² and twice the hemisphere’s volume.

**Example 3 — Spheres melted into a cone:** Three metal spheres of radii $3$, $4$ and $5$ cm are melted into one cone of radius $6$ cm. Find its height.

1. Total sphere volume $=\frac43\pi(3^3+4^3+5^3)=\frac43\pi(27+64+125)=288\pi$ cm³.
2. Cone volume $=\frac13\pi(6)^2h=12\pi h$.
3. Equate volumes: $12\pi h=288\pi$.
4. Therefore $h=24$ cm.

**Example 4 — Sphere drawn into wire:** A sphere of radius $6$ cm is melted and drawn into a cylindrical wire of radius $0.2$ cm. Find the wire length.

1. Sphere volume $=\frac43\pi(6)^3=288\pi$ cm³.
2. Wire volume $=\pi(0.2)^2L=0.04\pi L$.
3. Equating, $L=288/0.04=7200$ cm.
4. Hence the wire is $72$ m long; converting centimetres to metres is the final step.

**Common mistake to avoid:** The TSA of a **solid** hemisphere is $3\pi r^2$, not $2\pi r^2$; the latter counts only its curved surface.
""",

    "P03.T04.S01": r"""
Trigonometric ratios describe relationships between sides of a right triangle. For angle $\theta$, $\sin\theta=\frac{\text{opposite}}{\text{hypotenuse}}$, $\cos\theta=\frac{\text{adjacent}}{\text{hypotenuse}}$, and $\tan\theta=\frac{\text{opposite}}{\text{adjacent}}$. Their reciprocals are $\csc\theta=1/\sin\theta$, $\sec\theta=1/\cos\theta$, and $\cot\theta=1/\tan\theta$.

Learn the standard table by patterns rather than isolated memory:

| Angle | $0^\circ$ | $30^\circ$ | $45^\circ$ | $60^\circ$ | $90^\circ$ |
|---|---|---|---|---|---|
| $\sin$ | $0$ | $1/2$ | $1/\sqrt2$ | $\sqrt3/2$ | $1$ |
| $\cos$ | $1$ | $\sqrt3/2$ | $1/\sqrt2$ | $1/2$ | $0$ |
| $\tan$ | $0$ | $1/\sqrt3$ | $1$ | $\sqrt3$ | undefined |

For sine, write $\sqrt0/2,\sqrt1/2,\sqrt2/2,\sqrt3/2,\sqrt4/2$. Cosine reverses this order, and tangent is sine divided by cosine.

Degrees and radians measure the same turn: $180^\circ=\pi$ radians. Therefore degrees to radians requires multiplying by $\pi/180$, and radians to degrees requires multiplying by $180/\pi$. In a right triangle, label sides only after choosing the angle being studied. Opposite and adjacent interchange when the selected acute angle changes, but the hypotenuse remains opposite the right angle.

Radians are especially useful for arc length: for a circle of radius $r$, an angle $\theta$ measured in radians gives arc length $s=r\theta$. An arc of a $14$ cm circle subtending $\pi/3$ radians is therefore $14\pi/3$ cm. If the angle is supplied in degrees, convert it first or use the degree arc formula. One radian is approximately $57.3^\circ$, not $60^\circ$ exactly.

**Example 1 — Read ratios from sides:** A right triangle has legs $3$ and $4$, and hypotenuse $5$. For the angle opposite side $3$, find all six ratios.

1. Opposite $=3$, adjacent $=4$, hypotenuse $=5$.
2. $\sin\theta=3/5$, $\cos\theta=4/5$, $\tan\theta=3/4$.
3. Reciprocals give $\csc\theta=5/3$, $\sec\theta=5/4$, $\cot\theta=4/3$.
4. Ratios are dimensionless because they compare lengths.

**Example 2 — Standard values:** Evaluate $2\sin30^\circ+3\cos60^\circ-\tan45^\circ$.

1. Substitute $\sin30^\circ=1/2$, $\cos60^\circ=1/2$, and $\tan45^\circ=1$.
2. The expression becomes $2(1/2)+3(1/2)-1$.
3. This is $1+1.5-1=1.5$.
4. Hence the value is $\frac32$.

**Example 3 — Degree-radian conversion:** Convert $135^\circ$ to radians and $7\pi/10$ radians to degrees.

1. $135^\circ=135\times\pi/180=3\pi/4$ radians.
2. $\frac{7\pi}{10}\times\frac{180}{\pi}=126^\circ$.
3. Notice that $\pi$ cancels in the second conversion.
4. Both angles lie in the second quadrant, a useful consistency check.

**Example 4 — Find a right-triangle side:** In right triangle ABC, $\angle B=90^\circ$, $\angle A=60^\circ$, and hypotenuse AC $=20$ cm. Find BC and AB.

1. BC is opposite $60^\circ$, so $BC=AC\sin60^\circ$.
2. $BC=20\times\sqrt3/2=10\sqrt3$ cm.
3. AB is adjacent to $60^\circ$, so $AB=AC\cos60^\circ=20\times1/2=10$ cm.
4. Pythagoras confirms $(10\sqrt3)^2+10^2=400=20^2$.

**Common mistake to avoid:** Sine and cosine are below $1$ for acute non-zero angles, while tangent can exceed $1$; also, $\tan90^\circ$ is undefined rather than zero.
""",
    "P03.T04.S02": r"""
The three Pythagorean identities are $\sin^2\theta+\cos^2\theta=1$, $1+\tan^2\theta=\sec^2\theta$, and $1+\cot^2\theta=\csc^2\theta$. Rearrange them when needed: $\sec^2\theta-\tan^2\theta=1$ and $\csc^2\theta-\cot^2\theta=1$. The notation $\sin^2\theta$ means $(\sin\theta)^2$.

Complementary angles sum to $90^\circ$. Their ratios interchange: $\sin A=\cos(90^\circ-A)$, $\tan A=\cot(90^\circ-A)$, and $\sec A=\csc(90^\circ-A)$. This often cancels paired terms in long expressions.

When $\sin\theta>0$, $\sin\theta+\csc\theta\geq2$. Equality occurs only when $\sin\theta=1$, so the relation $\sin\theta+\csc\theta=2$ gives $\theta=90^\circ$ within $0^\circ<\theta\leq90^\circ$. If “acute” is used strictly, $90^\circ$ is excluded and equality is impossible. More generally, $x+1/x=2$ directly implies $x=1$ for positive $x$. Follow the question’s domain carefully.

When a question asks for a value at a standard angle, value-putting is a quick check after simplification. Choose an angle such as $45^\circ$ only if it satisfies any given condition; it is a verification tool, not a replacement for a required general proof.

The squared identities are often used as differences of squares. Thus $\sec^2\theta-\tan^2\theta=(\sec\theta-\tan\theta)(\sec\theta+\tan\theta)=1$. If $\sec\theta+\tan\theta=5$, then $\sec\theta-\tan\theta=1/5$; adding and subtracting gives $\sec\theta=13/5$ and $\tan\theta=12/5$. This avoids a long simultaneous quadratic calculation.

Complementary pairs also simplify products and sums across $1^\circ$ to $89^\circ$. For example, $\tan1^\circ\tan89^\circ=1$ because $\tan89^\circ=\cot1^\circ$. Similarly, $\sin^220^\circ+\sin^270^\circ=\sin^220^\circ+\cos^220^\circ=1$. Group pairs first and handle any unpaired middle angle, such as $45^\circ$, separately.

A neat simplification should always preserve the domain: secant and tangent are undefined where cosine is zero, while cosecant and cotangent are undefined where sine is zero. This matters when cancelling factors from both sides of a trigonometric equation.

**Example 1 — Basic identity:** If $\sin\theta=3/5$ for acute $\theta$, find $\cos\theta$ and $\tan\theta$.

1. $\cos^2\theta=1-\sin^2\theta=1-9/25=16/25$.
2. Since $\theta$ is acute, $\cos\theta=4/5$.
3. $\tan\theta=\sin\theta/\cos\theta=(3/5)/(4/5)=3/4$.
4. The $3$-$4$-$5$ triangle gives the same result.

**Example 2 — Secant and tangent:** If $\tan\theta=5/12$ for acute $\theta$, find $\sec\theta$.

1. Use $1+\tan^2\theta=\sec^2\theta$.
2. $\sec^2\theta=1+25/144=169/144$.
3. Since secant is positive for acute $\theta$, $\sec\theta=13/12$.
4. Therefore $\cos\theta=12/13$.

**Example 3 — Complementary angles:** Evaluate $\sin25^\circ\sin65^\circ-\cos25^\circ\cos65^\circ$.

1. Since $\sin65^\circ=\cos25^\circ$ and $\cos65^\circ=\sin25^\circ$, substitute these.
2. Expression $=\sin25^\circ\cos25^\circ-\cos25^\circ\sin25^\circ$.
3. The terms cancel, giving $0$.
4. It also equals $-\cos(25^\circ+65^\circ)=-\cos90^\circ=0$.

**Example 4 — Reciprocal equation and value-putting:** Given $\tan\theta+\cot\theta=2$ for acute $\theta$, find $\theta$ and evaluate $\tan^{10}\theta+\cot^{10}\theta$.

1. Put $x=\tan\theta>0$, so $\cot\theta=1/x$.
2. $x+1/x=2$ gives $x^2-2x+1=0$, hence $(x-1)^2=0$.
3. Thus $x=1$, so $\tan\theta=1$ and $\theta=45^\circ$.
4. Since $\cot45^\circ=1$ also, the requested sum is $1^{10}+1^{10}=2$.

To choose an identity quickly, look at which ratios appear together. Sine with cosine suggests $\sin^2+\cos^2=1$; tangent with secant suggests the second identity; cotangent with cosecant suggests the third. When only one ratio is known, drawing a right triangle gives all six and also makes the sign decision visible. Substitute standard values only at the end to keep exact square roots from being lost during intermediate arithmetic.

**Common mistake to avoid:** $\sin^2\theta+\cos^2\theta=1$ does not allow you to take square roots term by term; $\sin\theta+\cos\theta$ is generally not equal to $1$.
""",
    "P03.T04.S03": r"""
In a $45^\circ$-$45^\circ$-$90^\circ$ triangle, the legs are equal and side ratios are $1:1:\sqrt2$. In a $30^\circ$-$60^\circ$-$90^\circ$ triangle, side ratios opposite those angles are $1:\sqrt3:2$. These ratios explain why $\tan45^\circ=1$, $\tan30^\circ=1/\sqrt3$, and $\tan60^\circ=\sqrt3$.

An **angle of elevation** is measured upward from the observer’s horizontal line to an object. An **angle of depression** is measured downward from horizontal; it equals the angle of elevation from the object to the observer because horizontal lines are parallel. In a tower problem, usually $\tan\theta=\frac{\text{height}}{\text{horizontal distance}}$. Include the observer’s height when the question gives it.

For two-position problems, draw both right triangles before assigning variables. For shadows, the sun’s elevation and the object’s height connect through $\tan\theta=\text{height}/\text{shadow length}$.

Decide whether the observer moves towards or away from the object. Moving towards increases the angle of elevation, and moving away decreases it. When the two observation points lie on opposite sides of a tower, their distances from the foot are added; when they lie on the same side, subtract them to obtain the separation. If the observer’s eye is $1.6$ m above ground, calculate the height above eye level first and then add $1.6$ m to obtain total tower height.

**Example 1 — Basic elevation:** From a point $20$ m away from a vertical tower, the angle of elevation of its top is $45^\circ$. Find the tower height.

1. $\tan45^\circ=h/20$.
2. Since $\tan45^\circ=1$, $h=20$ m.
3. The triangle is $45^\circ$-$45^\circ$-$90^\circ$, so height equals distance.
4. Eye level was not specified, so tower height is taken from ground level.

**Example 2 — Depression:** From the top of a $75$ m lighthouse, the angle of depression of a boat is $30^\circ$. Find its horizontal distance.

1. The boat’s angle of elevation from the top is also $30^\circ$ by alternate angles.
2. $\tan30^\circ=75/d=1/\sqrt3$.
3. Therefore $d=75\sqrt3$ m.
4. Numerically, this is about $129.9$ m.

**Example 3 — Two positions:** From a point, the elevation of a tower’s top is $60^\circ$. On moving $20$ m directly away, it becomes $30^\circ$. Find tower height.

1. Let the nearer distance be $x$ and height be $h$.
2. $\sqrt3=h/x$ and $1/\sqrt3=h/(x+20)$.
3. Thus $h=x\sqrt3$ and $h=(x+20)/\sqrt3$.
4. Equating gives $3x=x+20$, so $x=10$ m.
5. Therefore $h=10\sqrt3$ m.

**Example 4 — Shadow change:** A pole’s shadow is $6$ m when the sun’s elevation is $60^\circ$. Find the pole height and shadow length when the elevation becomes $30^\circ$.

1. At $60^\circ$, $\sqrt3=h/6$, so $h=6\sqrt3$ m.
2. At $30^\circ$, $1/\sqrt3=h/s$.
3. $s=h\sqrt3=6\sqrt3\times\sqrt3=18$ m.
4. The lower sun produces the longer shadow, as expected.

**Common mistake to avoid:** Angles of elevation and depression are measured from the **horizontal**, not from the vertical tower or pole.
""",
    "P03.T05.S01": r"""
Data interpretation begins with reading the title, units, categories and total. A **table** organises exact values; a **bar diagram** compares category sizes; a **histogram** represents continuous class intervals, with bars touching because there are no category gaps; a **pie chart** shows shares of one whole.

For a pie chart, $360^\circ=100\%$, so $1\%=3.6^\circ$. A component with value $x$ out of total $T$ has angle $\frac{x}{T}\times360^\circ$ and share $\frac{x}{T}\times100\%$. Reverse these formulas when the angle is given.

“Percent more” uses $\frac{\text{larger}-\text{smaller}}{\text{smaller}}\times100$. “Percent less” uses the larger comparison value as denominator when saying how much less the smaller is than the larger. Always repeat the sentence “relative to …” to choose the base. Ratios should be simplified, and averages use total value divided by number of observations.

Before calculating, scan whether figures are absolute values, percentages or index numbers. Do not add percentages from different bases as though they were quantities. In a table with rows and columns, verify whether the requested total is across years for one category or across categories for one year. Approximation is useful only after an estimate confirms the order of magnitude; preserve exact fractions through intermediate steps when options are close.

**Example 1 — Bar diagram:** A bar chart shows monthly sales of Rs. $24{,}000$, Rs. $30{,}000$ and Rs. $36{,}000$ in three months. Find total sales, average sales and the percentage rise from the first to third month.

1. Total $=24000+30000+36000=90000$.
2. Average $=90000/3=\text{Rs. }30000$.
3. Increase $=36000-24000=12000$.
4. Percentage rise relative to the first month $=12000/24000\times100=50\%$.

**Example 2 — Pie chart:** In a $720$ student school pie chart, science students occupy $90^\circ$. Find their number and percentage.

1. Fraction $=90/360=1/4$.
2. Students $=720/4=180$.
3. Percentage $=25\%$.
4. Alternatively, $90^\circ/3.6^\circ=25\%$.

**Example 3 — Table, percent more and less:** A table gives A’s output as $500$ units and B’s as $400$. How much more is A than B, and how much less is B than A?

1. Difference $=500-400=100$ units.
2. A relative to B: $100/400\times100=25\%$ more.
3. B relative to A: $100/500\times100=20\%$ less.
4. The percentages differ because their bases differ.

**Example 4 — Histogram and ratio mini-set:** A histogram’s equal-width classes $0$–$10$, $10$–$20$ and $20$–$30$ have frequencies $8,12,20$. Find the total, modal class, middle-class share and ratio of first-class to last-class frequency.

1. Total frequency $=8+12+20=40$.
2. Highest frequency is $20$, so the modal class is $20$–$30$.
3. Middle-class share $=12/40\times100=30\%$.
4. First:last ratio $=8:20=2:5$; average class frequency is $40/3=13\frac13$.

For unequal class widths, compare frequency density rather than bar height alone, since histogram bar **area** represents frequency.

**Common mistake to avoid:** When converting a pie-chart percentage to an angle, multiply by $3.6^\circ$; do not multiply the percentage by $360^\circ$ directly.
""",
}


QUANT_EXTRA_MCQS: List[Dict[str, Any]] = [
    {
        "topic": "Arithmetic — Number system and remainders",
        "leafId": "P03.T01.S01",
        "stem": "What is the smallest positive number that leaves remainder 7 when divided by 8, 12 or 18?",
        "options": [
            {"label": "A", "text": "65"},
            {"label": "B", "text": "72"},
            {"label": "C", "text": "79"},
            {"label": "D", "text": "151"},
        ],
        "answer": "C",
        "explanation": "Subtracting 7 gives a common multiple of 8, 12 and 18. Their LCM is 72, so the smallest required number is 72 + 7 = 79.",
    },
    {
        "topic": "Arithmetic — Successive percentage change",
        "leafId": "P03.T01.S02",
        "stem": "A value increases by 20% and then decreases by 10%. What is the net percentage change?",
        "options": [
            {"label": "A", "text": "8% increase"},
            {"label": "B", "text": "10% increase"},
            {"label": "C", "text": "8% decrease"},
            {"label": "D", "text": "2% increase"},
        ],
        "answer": "A",
        "explanation": "The final value is 1.20 × 0.90 = 1.08 times the original, so the net change is an 8% increase.",
    },
    {
        "topic": "Arithmetic — Price and consumption",
        "leafId": "P03.T01.S02",
        "stem": "The price of rice rises by 25%. By what percentage should consumption fall so that expenditure remains unchanged?",
        "options": [
            {"label": "A", "text": "15%"},
            {"label": "B", "text": "20%"},
            {"label": "C", "text": "25%"},
            {"label": "D", "text": "30%"},
        ],
        "answer": "B",
        "explanation": "Required reduction = 25/(100 + 25) × 100 = 20%. The new price is 1.25 times the old, so consumption becomes 1/1.25 = 0.8 of the original.",
    },
    {
        "topic": "Arithmetic — Mean proportional",
        "leafId": "P03.T01.S03",
        "stem": "What is the mean proportional between 12 and 27?",
        "options": [
            {"label": "A", "text": "16"},
            {"label": "B", "text": "18"},
            {"label": "C", "text": "19.5"},
            {"label": "D", "text": "20"},
        ],
        "answer": "B",
        "explanation": "Mean proportional = √(12 × 27) = √324 = 18. It satisfies 12:18 = 18:27.",
    },
    {
        "topic": "Arithmetic — Consecutive-number average",
        "leafId": "P03.T01.S04",
        "stem": "The average of five consecutive even numbers is 26. What is the smallest of these numbers?",
        "options": [
            {"label": "A", "text": "20"},
            {"label": "B", "text": "22"},
            {"label": "C", "text": "24"},
            {"label": "D", "text": "26"},
        ],
        "answer": "B",
        "explanation": "For five consecutive numbers, the average is the middle (third) number. The sequence is 22, 24, 26, 28, 30, so the smallest is 22.",
    },
    {
        "topic": "Arithmetic — CI and SI difference",
        "leafId": "P03.T01.S05",
        "stem": "What is the difference between compound interest and simple interest on Rs. 10,000 for 2 years at 10% per annum, compounded annually?",
        "options": [
            {"label": "A", "text": "Rs. 50"},
            {"label": "B", "text": "Rs. 100"},
            {"label": "C", "text": "Rs. 200"},
            {"label": "D", "text": "Rs. 210"},
        ],
        "answer": "B",
        "explanation": "For two years, CI − SI = P(r/100)² = 10,000 × (10/100)² = Rs. 100.",
    },
    {
        "topic": "Arithmetic — Same selling price trap",
        "leafId": "P03.T01.S06",
        "stem": "Two articles are sold at the same price, one at 20% profit and the other at 20% loss. What is the overall result?",
        "options": [
            {"label": "A", "text": "No profit or loss"},
            {"label": "B", "text": "2% loss"},
            {"label": "C", "text": "4% profit"},
            {"label": "D", "text": "4% loss"},
        ],
        "answer": "D",
        "explanation": "For equal selling prices and equal opposite percentages x, the overall loss is x²/100 percent. Thus the loss is 20²/100 = 4%.",
    },
    {
        "topic": "Arithmetic — Compound partnership",
        "leafId": "P03.T01.S07",
        "stem": "A invests Rs. 12,000 for 12 months and B invests Rs. 18,000 for 8 months. What is their profit-sharing ratio?",
        "options": [
            {"label": "A", "text": "1:1"},
            {"label": "B", "text": "2:3"},
            {"label": "C", "text": "3:2"},
            {"label": "D", "text": "4:3"},
        ],
        "answer": "A",
        "explanation": "Capital-time contributions are 12,000 × 12 = 144,000 and 18,000 × 8 = 144,000. Their ratio is therefore 1:1.",
    },
    {
        "topic": "Arithmetic — Alligation",
        "leafId": "P03.T01.S08",
        "stem": "In what ratio must rice costing Rs. 30/kg and Rs. 50/kg be mixed to obtain a mixture worth Rs. 42/kg?",
        "options": [
            {"label": "A", "text": "3:2"},
            {"label": "B", "text": "2:3"},
            {"label": "C", "text": "4:3"},
            {"label": "D", "text": "3:4"},
        ],
        "answer": "B",
        "explanation": "Cheaper:dearer = (50 − 42):(42 − 30) = 8:12 = 2:3. Check: (2 × 30 + 3 × 50)/5 = 42.",
    },
    {
        "topic": "Arithmetic — Trains",
        "leafId": "P03.T01.S09",
        "stem": "A 180 m long train travels at 54 km/h. How long does it take to cross a pole?",
        "options": [
            {"label": "A", "text": "10 seconds"},
            {"label": "B", "text": "12 seconds"},
            {"label": "C", "text": "15 seconds"},
            {"label": "D", "text": "18 seconds"},
        ],
        "answer": "B",
        "explanation": "54 km/h = 54 × 5/18 = 15 m/s. Crossing a pole requires 180 m, so time = 180/15 = 12 seconds.",
    },
    {
        "topic": "Arithmetic — Time and work",
        "leafId": "P03.T01.S10",
        "stem": "A can complete a job in 12 days and B in 18 days. Working together, how long will they take?",
        "options": [
            {"label": "A", "text": "6 days"},
            {"label": "B", "text": "7 days"},
            {"label": "C", "text": "7.2 days"},
            {"label": "D", "text": "15 days"},
        ],
        "answer": "C",
        "explanation": "Combined rate = 1/12 + 1/18 = 5/36 of the job per day. Time = 36/5 = 7.2 days.",
    },
    {
        "topic": "Algebra — Reciprocal identity",
        "leafId": "P03.T02.S01",
        "stem": "If x + 1/x = 3, what is the value of x² + 1/x²?",
        "options": [
            {"label": "A", "text": "5"},
            {"label": "B", "text": "6"},
            {"label": "C", "text": "7"},
            {"label": "D", "text": "9"},
        ],
        "answer": "C",
        "explanation": "Squaring gives x² + 2 + 1/x² = 9. Therefore x² + 1/x² = 9 − 2 = 7.",
    },
    {
        "topic": "Algebra — Conditions for linear solutions",
        "leafId": "P03.T02.S02",
        "stem": "How many solutions do the equations 2x + 3y = 6 and 4x + 6y = 12 have?",
        "options": [
            {"label": "A", "text": "No solution"},
            {"label": "B", "text": "Exactly one solution"},
            {"label": "C", "text": "Exactly two solutions"},
            {"label": "D", "text": "Infinitely many solutions"},
        ],
        "answer": "D",
        "explanation": "The second equation is twice the first, so both describe the same line. Every point on that line is a solution.",
    },
    {
        "topic": "Geometry — Centroid",
        "leafId": "P03.T03.S01",
        "stem": "Centroid G lies on median AD of triangle ABC. If AD = 15 cm, what is AG?",
        "options": [
            {"label": "A", "text": "5 cm"},
            {"label": "B", "text": "7.5 cm"},
            {"label": "C", "text": "10 cm"},
            {"label": "D", "text": "12 cm"},
        ],
        "answer": "C",
        "explanation": "The centroid divides a median in the ratio 2:1 from the vertex. Hence AG = (2/3) × 15 = 10 cm.",
    },
    {
        "topic": "Geometry — Similar triangles",
        "leafId": "P03.T03.S02",
        "stem": "The corresponding sides of two similar triangles are in the ratio 3:5. What is the ratio of their areas?",
        "options": [
            {"label": "A", "text": "3:5"},
            {"label": "B", "text": "6:10"},
            {"label": "C", "text": "9:25"},
            {"label": "D", "text": "27:125"},
        ],
        "answer": "C",
        "explanation": "Areas of similar triangles are proportional to the squares of corresponding sides, so the area ratio is 3²:5² = 9:25.",
    },
    {
        "topic": "Geometry — Tangent length",
        "leafId": "P03.T03.S03",
        "stem": "From an external point 13 cm from a circle’s centre, a tangent is drawn. If the radius is 5 cm, what is the tangent length?",
        "options": [
            {"label": "A", "text": "8 cm"},
            {"label": "B", "text": "10 cm"},
            {"label": "C", "text": "12 cm"},
            {"label": "D", "text": "18 cm"},
        ],
        "answer": "C",
        "explanation": "The radius is perpendicular to the tangent. Tangent length = √(13² − 5²) = √144 = 12 cm.",
    },
    {
        "topic": "Geometry — Regular polygons",
        "leafId": "P03.T03.S04",
        "stem": "Each exterior angle of a regular polygon is 24°. How many sides does it have?",
        "options": [
            {"label": "A", "text": "12"},
            {"label": "B", "text": "15"},
            {"label": "C", "text": "18"},
            {"label": "D", "text": "24"},
        ],
        "answer": "B",
        "explanation": "The exterior angles total 360°, so n = 360/24 = 15 sides.",
    },
    {
        "topic": "Mensuration — Cone",
        "leafId": "P03.T03.S05",
        "stem": "What is the volume of a cone with radius 3 cm and height 4 cm?",
        "options": [
            {"label": "A", "text": "12π cm³"},
            {"label": "B", "text": "24π cm³"},
            {"label": "C", "text": "36π cm³"},
            {"label": "D", "text": "48π cm³"},
        ],
        "answer": "A",
        "explanation": "Cone volume = (1/3)πr²h = (1/3)π × 3² × 4 = 12π cm³.",
    },
    {
        "topic": "Mensuration — Solid hemisphere",
        "leafId": "P03.T03.S06",
        "stem": "Using π = 22/7, what is the total surface area of a solid hemisphere of radius 7 cm?",
        "options": [
            {"label": "A", "text": "154 cm²"},
            {"label": "B", "text": "308 cm²"},
            {"label": "C", "text": "440 cm²"},
            {"label": "D", "text": "462 cm²"},
        ],
        "answer": "D",
        "explanation": "A solid hemisphere’s TSA is 3πr², including its flat face. Thus TSA = 3 × (22/7) × 7² = 462 cm².",
    },
    {
        "topic": "Trigonometry — Standard values",
        "leafId": "P03.T04.S01",
        "stem": "What is the value of sin 30° + cos 60°?",
        "options": [
            {"label": "A", "text": "0"},
            {"label": "B", "text": "1/2"},
            {"label": "C", "text": "1"},
            {"label": "D", "text": "√3/2"},
        ],
        "answer": "C",
        "explanation": "sin 30° = 1/2 and cos 60° = 1/2, so their sum is 1.",
    },
    {
        "topic": "Trigonometry — Complementary ratios",
        "leafId": "P03.T04.S02",
        "stem": "What is the value of tan 45° + cot 45°?",
        "options": [
            {"label": "A", "text": "0"},
            {"label": "B", "text": "1"},
            {"label": "C", "text": "2"},
            {"label": "D", "text": "√2"},
        ],
        "answer": "C",
        "explanation": "tan 45° = 1 and cot 45° = 1, so the required value is 2.",
    },
    {
        "topic": "Trigonometry — Heights and distances",
        "leafId": "P03.T04.S03",
        "stem": "The angle of elevation of a 20 m tower’s top is 30° from a ground point. What is the horizontal distance from that point to the tower?",
        "options": [
            {"label": "A", "text": "10 m"},
            {"label": "B", "text": "20 m"},
            {"label": "C", "text": "20√3 m"},
            {"label": "D", "text": "40 m"},
        ],
        "answer": "C",
        "explanation": "tan 30° = 20/d, so 1/√3 = 20/d. Therefore d = 20√3 m.",
    },
    {
        "topic": "Data interpretation — Pie chart",
        "leafId": "P03.T05.S01",
        "stem": "A sector of 90° in a pie chart represents what percentage of the total?",
        "options": [
            {"label": "A", "text": "20%"},
            {"label": "B", "text": "25%"},
            {"label": "C", "text": "30%"},
            {"label": "D", "text": "40%"},
        ],
        "answer": "B",
        "explanation": "Percentage = 90/360 × 100 = 25%. Equivalently, 90°/3.6° = 25%.",
    },
    {
        "topic": "Data interpretation — Percentage comparison",
        "leafId": "P03.T05.S01",
        "stem": "A table shows A’s output as 600 units and B’s as 480 units. A’s output is what percentage more than B’s?",
        "options": [
            {"label": "A", "text": "20%"},
            {"label": "B", "text": "22.5%"},
            {"label": "C", "text": "25%"},
            {"label": "D", "text": "30%"},
        ],
        "answer": "C",
        "explanation": "The base is B’s output. Required percentage = (600 − 480)/480 × 100 = 120/480 × 100 = 25%.",
    },
]
