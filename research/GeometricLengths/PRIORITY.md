# Literature check, 30 November 2026

For positive length L, let C(L,k) be the middle coefficient of
(1 + x + ... + x^(L-1))^(2k). The extension classifies the lengths satisfying
v₂(C(L,k)) = s₂((L-1)k) for every k.

- OEIS A077042 catalogs the two-parameter array of central polynomial coefficients. Its entry gives the coefficient interpretation. https://oeis.org/A077042
- OEIS A402341 records Sajid Khan Hussain's fixed-length conjecture for L=16. The trureturing development proves this case and supplies the general lifting machinery adapted in PriorLift.lean. https://oeis.org/A402341 and https://www.trureturing.org/research/oeis-a402341-hussain-central-coefficient-valuation/
- Rows L=4 and L=8 are A005190 and A025013. The even part of A005190 is separately indexed as A005721. Their indexed descriptions locate these cases in earlier work. https://oeis.org/A005190 and https://oeis.org/A005721 and https://oeis.org/A025013
- Steffen Eger, “Some Elementary Congruences for the Number of Weighted Integer Compositions” (2015), Theorem 21, gives a Lucas-type congruence modulo a prime for general weighted coefficients. Its proof cites Bollinger and Burchard for the classical extended coefficients. A congruence modulo the prime determines parity at p=2. The theorem stated there does not determine arbitrarily high valuations. https://cs.uwaterloo.ca/journals/JIS/VOL18/Eger/eger11.html
- Straub, Moll and Amdeberhan's “k-central binomial coefficients” are coefficients of (1−k²x)^(-1/k). Their similarly named sequences differ from the geometric-polynomial coefficients considered here. https://arminstraub.com/downloads/math/cenbin-nook.pdf

Targeted searches for the general assertion, the array number, individual row numbers, “central polynomial coefficients”, “extended binomial coefficients”, “quadrinomial” and “octonomial”, with “binary digit sum”, “2-adic valuation” and “power of two”, did not locate the all-length equivalence in the materials examined. This is a scoped priority check. The work can be described as a generalization of the fixed-length result; priority in the mathematical literature is undetermined.
