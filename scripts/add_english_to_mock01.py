# -*- coding: utf-8 -*-
"""Add accurate English translations (question_en, options_en, explanation_en) to Mock 01."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from mock01_sec1_2 import MATHS_QUESTIONS, REASONING_QUESTIONS
from mock01_sec4_5 import GA_QUESTIONS, COMPUTER_QUESTIONS

EN_DATA = {
    # --- MATHS (m1..m30) ---
    "m1": (
        "If the 9-digit number 72x8431y4 is completely divisible by 36, what is the value of (2x - y) for the maximum possible value of y?",
        ["8", "10", "6", "12"],
        "36 = 4 × 9. For divisibility by 4, y4 must be divisible by 4, so max y = 8. Digit sum = 37 + x; for divisibility by 9, x = 8 (sum = 45). Thus 2x - y = 16 - 8 = 8."
    ),
    "m2": (
        "What will be the remainder when (7^81 + 7^82 + 7^83) is divided by 399?",
        ["0", "7", "14", "1"],
        "7^81(1 + 7 + 49) = 7^81 × 57. Since 399 = 7 × 57, it is completely divisible by 399. Remainder = 0."
    ),
    "m3": (
        "The HCF of two numbers is 18 and their sum is 288. How many such pairs of numbers are possible?",
        ["4", "3", "2", "5"],
        "Let numbers be 18a and 18b with HCF(a,b)=1. a + b = 16. Coprime pairs: (1,15), (3,13), (5,11), (7,9). Total 4 pairs."
    ),
    "m4": (
        "A person spends 75% of his income. If his income increases by 20% and his expenditure increases by 10%, by what percentage will his savings increase?",
        ["50%", "40%", "35%", "45%"],
        "Let Income = 100, Exp = 75, Savings = 25. New Income = 120, New Exp = 82.5, New Savings = 37.5. Increase = (12.5/25)×100 = 50%."
    ),
    "m5": (
        "A shopkeeper marks an article 40% above its cost price and gives two successive discounts of 15% and 10%. If he makes a profit of ₹213, what is the marked price of the article?",
        ["₹4,200", "₹3,500", "₹4,000", "₹3,800"],
        "Let CP = 100, MP = 140. SP = 140 × 0.85 × 0.90 = 107.1. Profit = 7.1 units = ₹213 ⇒ 1 unit = ₹30. MP = 140 × 30 = ₹4,200."
    ),
    "m6": (
        "What will be the difference between compound interest (compounded annually) and simple interest on ₹12,000 at 10% per annum for 2 years 6 months?",
        ["₹246", "₹180", "₹216", "₹252"],
        "2.5 yr SI = ₹3,000. Amount after 2.5 yr CI = 12000 × 1.1 × 1.1 × 1.05 = ₹15,246 ⇒ CI = ₹3,246. Difference = ₹246."
    ),
    "m7": (
        "A vessel contains milk and water in the ratio 5 : 3. If 16 litres of mixture is drawn off and replaced with water, the new ratio becomes 3 : 5. What was the initial quantity of mixture (in litres)?",
        ["40 litres", "48 litres", "32 litres", "56 litres"],
        "Milk remaining = 5x - 10. (5x - 10)/8x = 3/8 ⇒ 2x = 10 ⇒ x = 5. Initial mixture = 8 × 5 = 40 litres."
    ),
    "m8": (
        "A and B together can complete a work in 12 days, B and C in 15 days, and C and A in 20 days. If all three work together for 4 days and then A and C leave, in how many days will B alone complete the remaining work?",
        ["12 days", "10 days", "15 days", "8 days"],
        "Total work = 60. A+B+C = 6 units/day; B = 3 units/day. Work in 4 days = 24. Remaining = 36. B takes 36/3 = 12 days."
    ),
    "m9": (
        "A boat covers 24 km upstream and 36 km downstream in 6 hours, while it covers 36 km upstream and 24 km downstream in 6.5 hours. What is the speed of the stream (in km/h)?",
        ["2 km/h", "3 km/h", "1.5 km/h", "2.5 km/h"],
        "Solving 24/u + 36/d = 6 and 36/u + 24/d = 6.5 gives u = 8 km/h and d = 12 km/h. Stream speed = (12 - 8)/2 = 2 km/h."
    ),
    "m10": (
        "The average of 15 numbers is 42. The average of the first 8 numbers is 39 and that of the last 8 numbers is 46. If the 8th number is removed, what is the average of the remaining 14 numbers?",
        ["41.43", "40.5", "42.2", "39.8"],
        "Sum of 15 = 630. 8th number = (8×39 + 8×46) - 630 = 50. Remaining sum = 580. Average = 580/14 = 41.43."
    ),
    "m11": (
        "If x + 1/x = 5 (where x > 1), what is the value of (x^4 - 1/x^4)?",
        ["115√21", "110√21", "125√21", "105√21"],
        "x - 1/x = √21, x² + 1/x² = 23. Thus x^4 - 1/x^4 = 23 × 5√21 = 115√21."
    ),
    "m12": (
        "If a + b + c = 11 and ab + bc + ca = 28, find the value of a³ + b³ + c³ - 3abc.",
        ["407", "396", "418", "385"],
        "a³+b³+c³-3abc = 11 × (121 - 3×28) = 11 × 37 = 407."
    ),
    "m13": (
        "If 4x² + y² + 9z² + 14 = 4x + 6y + 12z, what is the value of (2x + y + 3z)?",
        ["6", "7", "5", "8"],
        "(2x - 1)² + (y - 3)² + (3z - 2)² = 0 ⇒ 2x = 1, y = 3, 3z = 2 ⇒ Sum = 6."
    ),
    "m14": (
        "In ΔABC, ∠B = 90° and BD is perpendicular to hypotenuse AC. If AD = 9 cm and CD = 16 cm, what is the length of BD?",
        ["12 cm", "15 cm", "10 cm", "14 cm"],
        "BD² = AD × CD = 9 × 16 = 144 ⇒ BD = 12 cm."
    ),
    "m15": (
        "Two tangents PA and PB are drawn from an external point P to a circle with centre O. If ∠APB = 50°, what is the value of ∠OAB?",
        ["25°", "50°", "40°", "30°"],
        "∠AOB = 180° - 50° = 130°. Since OA = OB, ∠OAB = (180° - 130°)/2 = 25°."
    ),
    "m16": (
        "Two chords AB and CD of a circle intersect outside the circle at point P. If AB = 7 cm, BP = 5 cm, and DP = 6 cm, what is the length of CD?",
        ["4 cm", "5 cm", "6 cm", "3.5 cm"],
        "PA × PB = PC × PD ⇒ 12 × 5 = (CD + 6) × 6 ⇒ CD = 4 cm."
    ),
    "m17": (
        "Side BC of ΔABC is produced to D. If the bisectors of ∠ABC and ∠ACD meet at E and ∠BAC = 68°, what is the measure of ∠BEC?",
        ["34°", "68°", "44°", "56°"],
        "By theorem, ∠BEC = ∠BAC / 2 = 68° / 2 = 34°."
    ),
    "m18": (
        "A solid metallic sphere of radius 6 cm is melted to form small cylinders of radius 0.2 cm and height 12 cm. How many such cylinders can be formed?",
        ["600", "450", "500", "750"],
        "Volume of sphere = 288π; Volume of one cylinder = 0.48π. Count = 288 / 0.48 = 600."
    ),
    "m19": (
        "The base radius and height of a right circular cone are 7 cm and 24 cm respectively. What is its total surface area (in cm²)? (Take π = 22/7)",
        ["704", "550", "682", "748"],
        "Slant height l = 25 cm. TSA = πr(l + r) = (22/7) × 7 × 32 = 704 cm²."
    ),
    "m20": (
        "The diagonals of a rhombus are 16 cm and 30 cm. What is its perimeter (in cm)?",
        ["68 cm", "64 cm", "72 cm", "60 cm"],
        "Side = √(8² + 15²) = 17 cm. Perimeter = 4 × 17 = 68 cm."
    ),
    "m21": (
        "If sec θ + tan θ = 4, what is the value of cos θ?",
        ["8/17", "15/17", "17/8", "4/17"],
        "sec θ - tan θ = 1/4 ⇒ 2 sec θ = 17/4 ⇒ cos θ = 8/17."
    ),
    "m22": (
        "What is the value of (sin⁴θ - cos⁴θ + 1) cosec²θ?",
        ["2", "1", "0", "4"],
        "(sin²θ - cos²θ + 1) cosec²θ = (2 sin²θ) cosec²θ = 2."
    ),
    "m23": (
        "From the top of a 60 m high tower, the angles of depression of the top and bottom of a building are 30° and 60° respectively. What is the height of the building (in metres)?",
        ["40 m", "30 m", "45 m", "20√3 m"],
        "Distance d = 60/√3 = 20√3. Height difference = 20√3 × tan 30° = 20 m. Building height = 60 - 20 = 40 m."
    ),
    "m24": (
        "Find the sum of the Median and Mode of the following data: 12, 15, 11, 15, 18, 20, 15, 13, 19",
        ["30", "28", "32", "29"],
        "Sorted: 11, 12, 13, 15, 15, 15, 18, 19, 20. Median = 15, Mode = 15. Sum = 30."
    ),
    "m25": (
        "What is the Standard Deviation of the 5 observations 4, 6, 8, 10, 12?",
        ["2√2", "8", "√10", "4"],
        "Mean = 8. Variance = (16+4+0+4+16)/5 = 8. SD = √8 = 2√2."
    ),
    "m26": (
        "If the Mean of a distribution is 24.6 and the Median is 25.2, what is its Mode using the empirical formula?",
        ["26.4", "25.8", "24.0", "27.2"],
        "Mode = 3(25.2) - 2(24.6) = 75.6 - 49.2 = 26.4."
    ),
    "m27": (
        "Two fair dice are thrown simultaneously. What is the probability of getting a sum of at least 10?",
        ["1/6", "1/12", "5/36", "1/9"],
        "Favourable outcomes (sum ≥ 10): (4,6), (5,5), (6,4), (5,6), (6,5), (6,6) = 6. Probability = 6/36 = 1/6."
    ),
    "m28": (
        "A bag contains 5 red, 4 blue, and 3 green balls. If 2 balls are drawn at random, what is the probability that both balls are of the same colour?",
        ["19/66", "17/66", "21/66", "1/3"],
        "[C(5,2)+C(4,2)+C(3,2)] / C(12,2) = (10+6+3)/66 = 19/66."
    ),
    "m29": (
        "The table below shows the sales (in ₹ lakh) of two companies A and B over 4 years:\n<table><tr><th>Year</th><th>Company A</th><th>Company B</th></tr><tr><td>2022</td><td>120</td><td>150</td></tr><tr><td>2023</td><td>140</td><td>160</td></tr><tr><td>2024</td><td>180</td><td>140</td></tr><tr><td>2025</td><td>160</td><td>190</td></tr></table>\nTotal sales of Company A across all 4 years is what percentage less than that of Company B?",
        ["6.25%", "5.50%", "7.15%", "8.25%"],
        "A = 600, B = 640. Diff = 40. % less = (40/640)×100 = 6.25%."
    ),
    "m30": (
        "A pie chart shows a family's monthly expenditure (Total ₹72,000): Food = 120°, Rent = 90°, Education = 60°, Savings = 54°, Others = 36°. What is the combined amount (in ₹) for Education and Savings?",
        ["₹22,800", "₹24,000", "₹21,600", "₹25,200"],
        "(114° / 360°) × 72000 = 114 × 200 = ₹22,800."
    ),

    # --- REASONING (r1..r30) ---
    "r1": (
        "Six friends P, Q, R, S, T, and U are sitting around a circular table facing the centre. P is second to the right of T. S is sitting exactly between P and Q. R is to the immediate right of Q. Who is sitting to the immediate right of U?",
        ["P", "T", "R", "S"],
        "Counter-clockwise (right) order: T - U - P - S - Q - R. Thus P is to the immediate right of U."
    ),
    "r2": (
        "Seven persons A, B, C, D, E, F, and G are sitting in a straight row facing North. C is third to the left of D and neither is at an extreme end. B is second from the right end. A is to the immediate left of C. E is to the immediate right of G and immediate left of D. Who sits in the exact middle of the row?",
        ["E", "G", "D", "C"],
        "Left to right order: A(1), C(2), G(3), E(4), D(5), B(6), F(7). Middle (4th) = E."
    ),
    "r3": (
        "Eight friends A, B, C, D, E, F, G, and H sit around a square table facing the centre (4 at corners, 4 at mid-sides). A sits at a corner opposite H. B is immediate right of A. C is second to the right of B. D is immediate right of H. E is opposite C, and F is between A and C. Who sits to the immediate left of G?",
        ["D", "E", "C", "H"],
        "Counter-clockwise (right) order: A(1), B(2), F(3), C(4), H(5), D(6), G(7), E(8). Immediate left (clockwise) of G is D."
    ),
    "r4": (
        "Five students P, Q, R, S, and T sit on a bench facing South. P is immediate right of Q. S sits at one end and R is immediate left of S. T sits between P and R. Who sits at the extreme left end from the students' perspective?",
        ["Q", "S", "P", "R"],
        "Facing South, viewer's left-to-right order is S - R - T - P - Q. Students' extreme left end = Q."
    ),
    "r5": (
        "Statement: 'The government has decided to make digital health records mandatory in all urban hospitals.'\nAssumptions:\nI. Hospitals have or can develop the required infrastructure to maintain digital records.\nII. Digital health records can improve patient treatment efficiency.\nWhich assumption(s) is/are implicit?",
        ["Both I and II are implicit", "Only I is implicit", "Only II is implicit", "Neither I nor II is implicit"],
        "Implementing any policy implicitly assumes feasibility (I) and expected benefit (II)."
    ),
    "r6": (
        "Statement: 'E-waste generation in major cities has increased by 35% over the last two years.'\nCourses of Action:\nI. The government should expand authorized e-waste recycling centres.\nII. Citizens should immediately stop using all electronic devices.\nWhich course of action logically follows?",
        ["Only I follows", "Only II follows", "Both I and II follow", "Neither I nor II follows"],
        "Expanding recycling centres (I) is practical; banning all electronics (II) is extreme and impractical."
    ),
    "r7": (
        "Statement: 'Should mandatory attendance at the college level be abolished?'\nArguments:\nI. Yes, it will give students freedom to focus on self-study and skill development.\nII. No, without regular classes most students may become undisciplined and academic quality may drop.\nWhich argument is strong?",
        ["Both I and II are strong", "Only I is strong", "Only II is strong", "Neither I nor II is strong"],
        "Both arguments present balanced, practical perspectives directly relevant to the issue."
    ),
    "r8": (
        "Statement I: The region received 40% below-normal rainfall during this monsoon.\nStatement II: Water levels in several reservoirs fell below the danger mark, affecting irrigation.\nSelect the correct relationship:",
        ["Statement I is the cause and Statement II is its effect", "Statement II is the cause and Statement I is its effect", "Both are independent causes", "Both are effects of a common cause"],
        "Deficient rainfall (I) directly caused reservoir depletion and irrigation impact (II)."
    ),
    "r9": (
        "Statement: P ≥ Q > R = S ≤ T < U\nConclusions:\nI. P > S\nII. U > R",
        ["Both I and II are true", "Only I is true", "Only II is true", "Neither I nor II is true"],
        "P ≥ Q > R = S ⇒ P > S (True). R = S ≤ T < U ⇒ U > R (True)."
    ),
    "r10": (
        "Statement: A < B ≤ C = D; E > D ≥ F\nConclusions:\nI. E > A\nII. F ≤ C",
        ["Both I and II are true", "Only I is true", "Only II is true", "Neither I nor II is true"],
        "A < B ≤ C = D < E ⇒ E > A (True). C = D ≥ F ⇒ F ≤ C (True)."
    ),
    "r11": (
        "Which symbols should replace the question marks (?) respectively to make both M > K and L ≤ N definitely true?\nM ? N ≥ O ? L = K",
        [">, ≥", "=, <", "<, ≤", "≤, >"],
        "M > N ≥ O ≥ L = K ensures both M > K and L ≤ N."
    ),
    "r12": (
        "If 'A + B' means 'A is father of B', 'A - B' means 'A is mother of B', 'A × B' means 'A is brother of B', and 'A ÷ B' means 'A is sister of B', how is P related to S in 'P × Q - R ÷ S + T'?",
        ["Maternal Uncle", "Paternal Uncle", "Brother", "Father"],
        "R is sister of S and Q is mother of R ⇒ Q is mother of S. P is brother of Q ⇒ P is S's maternal uncle."
    ),
    "r13": (
        "Rohit walks 12 m North from his home, turns right and walks 15 m. Then he turns right and walks 20 m, then turns right and walks 15 m. Finally, he turns left and walks 4 m. How far and in which direction is he from his home?",
        ["12 m, South", "8 m, South", "12 m, North", "16 m, South"],
        "Path: (0,0) → (0,12) → (15,12) → (15,-8) → (0,-8) → (0,-12). Distance = 12 m South."
    ),
    "r14": (
        "In a row, Aman is 18th from the left and Bharat is 24th from the right. When they interchange positions, Aman becomes 29th from the left. How many persons are in the row?",
        ["52", "51", "53", "50"],
        "Total = 29 + 24 - 1 = 52."
    ),
    "r15": (
        "Five boxes A, B, C, D, and E are stacked one above another. C is just above A. B is not at the bottommost position and is just above E. D is below A but not at the bottom. If E is at the bottom, which box is at the top?",
        ["C", "A", "B", "D"],
        "Bottom to top: E, B, D, A, C. Topmost = C."
    ),
    "r16": (
        "Statements:\nAll laptops are computers.\nSome computers are tablets.\nNo tablet is a phone.\nConclusions:\nI. Some computers are not phones.\nII. Some laptops are tablets.",
        ["Only I follows", "Only II follows", "Both I and II follow", "Neither I nor II follows"],
        "Computers that are tablets cannot be phones (I follows). No definite relation between laptops and tablets (II does not follow)."
    ),
    "r17": (
        "Statements:\nOnly a few rivers are lakes.\nAll lakes are seas.\nConclusions:\nI. All rivers being seas is a possibility.\nII. Some seas are rivers.",
        ["Both I and II follow", "Only I follows", "Only II follows", "Neither I nor II follows"],
        "Some rivers are lakes which are all seas ⇒ Some seas are rivers (II). Rivers not lakes can still be seas (I possibility)."
    ),
    "r18": (
        "In a certain code language, 'VICTORY' is written as 'YLFWRUB'. How will 'SUCCESS' be written in that code?",
        ["VXFFHVV", "VXEFHVV", "UXFFHVV", "VXFFHUV"],
        "Each letter shifts by +3: S+3=V, U+3=X, C+3=F, C+3=F, E+3=H, S+3=V, S+3=V → VXFFHVV."
    ),
    "r19": (
        "If 'MANGO' is coded as '50' and 'APPLE' as '50', how will 'ORANGE' be coded?",
        ["60", "62", "58", "64"],
        "Sum of letter positions: O(15)+R(18)+A(1)+N(14)+G(7)+E(5) = 60."
    ),
    "r20": (
        "What will come in place of the question mark (?) in the series?\n7, 15, 32, 67, 138, ?",
        ["281", "276", "285", "279"],
        "7×2+1=15, 15×2+2=32, 32×2+3=67, 67×2+4=138, 138×2+5=281."
    ),
    "r21": (
        "What will be the next term in the letter series?\nAEI, FJN, KOS, PTX, ?",
        ["UYC", "VZC", "UYD", "TYC"],
        "Each letter increases by +5: P+5=U, T+5=Y, X+5=C → UYC."
    ),
    "r22": (
        "Select the option related to the third word in the same way as the second is related to the first:\nCardiology : Heart :: Nephrology : ?",
        ["Kidney", "Liver", "Brain", "Lungs"],
        "Cardiology is the study of the heart; Nephrology is the study of kidneys."
    ),
    "r23": (
        "Three of the following four number-pairs are alike in a certain way and one is different. Select the odd one:",
        ["(14, 210)", "(12, 132)", "(16, 240)", "(18, 306)"],
        "12×11=132, 16×15=240, 18×17=306 [n(n-1)], whereas 14×15=210 [n(n+1)]."
    ),
    "r24": (
        "In a survey of 100 students, 65 like Maths, 55 like Science, and 25 like both. How many students like neither Maths nor Science?",
        ["5", "10", "15", "0"],
        "At least one = 65 + 55 - 25 = 95. Neither = 100 - 95 = 5."
    ),
    "r25": (
        "Which of the following words CANNOT be formed using the letters of the word 'ENVIRONMENT'?",
        ["MOVEMENT", "MENTION", "REMOTE", "INVENT"],
        "'MOVEMENT' requires two 'M's, while 'ENVIRONMENT' has only one 'M'."
    ),
    "r26": (
        "Two positions of a dice are shown: Position 1 shows 2, 4, 6 and Position 2 shows 4, 5, 1 (clockwise from common face 4: 4→6→2 and 4→5→1). Which number is opposite to 6?",
        ["5", "1", "3", "2"],
        "Moving clockwise from 4: 4→6→2 and 4→5→1, so 6 is opposite to 5."
    ),
    "r27": (
        "A square sheet of paper is folded in half from top to bottom, and then folded in half from left to right. A circular hole is punched at the centre of the folded quarter. How many holes will appear when unfolded?",
        ["4", "2", "8", "1"],
        "Folding twice creates 4 layers; one hole in the centre produces 4 holes on unfolding."
    ),
    "r28": (
        "How many total squares are there in a 4×4 square grid (containing 16 unit 1×1 squares)?",
        ["30", "16", "25", "32"],
        "1² + 2² + 3² + 4² = 1 + 4 + 9 + 16 = 30."
    ),
    "r29": (
        "You are a team leader and two team members start arguing over personal differences right before an important project deadline. As an emotionally intelligent leader, what is your best first step?",
        [
            "Listen to both calmly in private, resolve the conflict, and refocus the team on the goal",
            "Remove both members from the project immediately",
            "Complain about them to senior management",
            "Ignore their argument completely"
        ],
        "Emotional intelligence involves empathy, active listening, and constructive conflict resolution."
    ),
    "r30": (
        "While working in a public office, an elderly citizen struggles to fill out an online form and looks distressed. What is the most appropriate socially intelligent response?",
        [
            "Politely assist them or guide them to the help desk",
            "Tell them to read the rulebook and leave",
            "Ignore them since it is not your duty",
            "Shout at them to wait in the queue"
        ],
        "Social intelligence and public service ethics call for empathy and polite assistance."
    ),

    # --- GENERAL AWARENESS (g1..g25) ---
    "g1": ("In which rock edict did Ashoka mention the appointment of 'Dhamma Mahamattas'?", ["Fifth Major Rock Edict", "Third Major Rock Edict", "Seventh Major Rock Edict", "Thirteenth Major Rock Edict"], "Ashoka mentioned the appointment of Dhamma Mahamattas in his Fifth Major Rock Edict."),
    "g2": ("Which ruler of the Delhi Sultanate established the 'Diwan-i-Kohi' (Department of Agriculture)?", ["Muhammad bin Tughlaq", "Alauddin Khilji", "Firoz Shah Tughlaq", "Ghiyasuddin Balban"], "Muhammad bin Tughlaq established Diwan-i-Amir-i-Kohi for agricultural improvement."),
    "g3": ("Who presided over the 1929 Lahore Session of the Indian National Congress where the 'Purna Swaraj' resolution was passed?", ["Jawaharlal Nehru", "Subhas Chandra Bose", "Sardar Vallabhbhai Patel", "Motilal Nehru"], "Jawaharlal Nehru presided over the December 1929 Lahore Session."),
    "g4": ("Who founded the 'Satyashodhak Samaj' in Maharashtra in 1873?", ["Jyotiba Phule", "Gopal Krishna Gokhale", "Mahadev Govind Ranade", "B.R. Ambedkar"], "Jyotiba Phule founded Satyashodhak Samaj in Pune in 1873."),
    "g5": ("Under which Article of the Indian Constitution is the President empowered to promulgate an 'Ordinance'?", ["Article 123", "Article 213", "Article 143", "Article 72"], "Article 123 empowers the President (and Article 213 the Governor) to issue ordinances."),
    "g6": ("By which Constitutional Amendment Act were 'Fundamental Duties' added to the Indian Constitution?", ["42nd Amendment (1976)", "44th Amendment (1978)", "86th Amendment (2002)", "52nd Amendment (1985)"], "The 42nd Amendment (1976) added Part IV-A (Article 51A) on the Swaran Singh Committee's recommendation."),
    "g7": ("Who appoints the Comptroller and Auditor General (CAG) of India?", ["President of India", "Prime Minister", "Public Accounts Committee", "Finance Minister"], "Under Article 148, the CAG is appointed by the President of India."),
    "g8": ("Which Article of the Indian Constitution provides for the establishment of an Inter-State Council?", ["Article 263", "Article 280", "Article 312", "Article 262"], "Article 263 provides for an Inter-State Council to coordinate between Centre and States."),
    "g9": ("Which of the following rivers flows westward like Narmada and Tapi into the Arabian Sea?", ["Mahi", "Mahanadi", "Godavari", "Kaveri"], "The Mahi river flows westward into the Gulf of Khambhat (Arabian Sea) and crosses the Tropic of Cancer twice."),
    "g10": ("The Karakoram, Ladakh, and Zanskar mountain ranges belong to which division of the Himalayas?", ["Trans-Himalayas", "Lesser Himalayas", "Shiwalik Range", "Purvanchal Hills"], "Karakoram, Ladakh, and Zanskar ranges form part of the Trans-Himalayas."),
    "g11": ("In which layer of the atmosphere is the highest concentration of Ozone (O₃) found?", ["Stratosphere", "Troposphere", "Mesosphere", "Ionosphere"], "The ozone layer lies mainly in the Stratosphere (15–35 km altitude)."),
    "g12": ("Black Soil (Regur) in India is considered most suitable for the cultivation of which crop?", ["Cotton", "Tea", "Jute", "Saffron"], "Black/Regur soil retains moisture well and is ideal for cotton cultivation."),
    "g13": ("What is the immediate effect on the economy when the RBI increases the 'Repo Rate'?", ["Market liquidity decreases and loans become costlier", "Money supply increases rapidly", "Bank deposit rates fall to zero", "Fiscal deficit ends automatically"], "Higher Repo Rate makes borrowing costlier for banks, reducing liquidity and curbing inflation."),
    "g14": ("What is the 'Gini Coefficient' used to measure?", ["Income or wealth inequality", "Rate of inflation", "Unemployment level", "GDP growth rate"], "The Gini Coefficient (0 to 1) measures income or wealth inequality in a country."),
    "g15": ("By which Constitutional Amendment Act was Goods and Services Tax (GST) introduced in India?", ["101st Amendment Act", "100th Amendment Act", "102nd Amendment Act", "99th Amendment Act"], "The 101st Constitutional Amendment Act, 2016 introduced GST from 1 July 2017."),
    "g16": ("Which type of lens is used to correct Myopia (nearsightedness)?", ["Concave Lens", "Convex Lens", "Cylindrical Lens", "Bifocal Lens"], "A diverging (Concave) lens is used to correct Myopia."),
    "g17": ("What is the SI unit of Electrical Resistance?", ["Ohm", "Volt", "Watt", "Ampere"], "The SI unit of electrical resistance is Ohm (Ω)."),
    "g18": ("What is the chemical name of 'Baking Soda'?", ["Sodium Bicarbonate (NaHCO₃)", "Sodium Carbonate (Na₂CO₃)", "Calcium Oxychloride", "Sodium Hydroxide"], "Baking soda is Sodium Bicarbonate (NaHCO₃)."),
    "g19": ("Brass is an alloy of which two metals?", ["Copper and Zinc (Cu + Zn)", "Copper and Tin (Cu + Sn)", "Lead and Tin (Pb + Sn)", "Iron and Nickel (Fe + Ni)"], "Brass is an alloy of Copper and Zinc, whereas Bronze is Copper and Tin."),
    "g20": ("Which organ's cells secrete the hormone 'Insulin' in the human body?", ["Beta cells of the Pancreas", "Liver", "Thyroid gland", "Adrenal gland"], "Beta cells of the Islets of Langerhans in the pancreas secrete insulin."),
    "g21": ("Which metal ion is present in Vitamin B12 (Cyanocobalamin)?", ["Cobalt", "Iron", "Magnesium", "Zinc"], "Vitamin B12 contains the Cobalt metal ion."),
    "g22": ("'Sattriya' is the classical dance form of which Indian state?", ["Assam", "Manipur", "Odisha", "Kerala"], "Sattriya is a classical dance form of Assam developed by Srimanta Sankardev."),
    "g23": ("In which state is India's first national park, Jim Corbett National Park (formerly Hailey National Park), located?", ["Uttarakhand", "Madhya Pradesh", "Assam", "Rajasthan"], "Established in 1936, Jim Corbett National Park is in Nainital district, Uttarakhand."),
    "g24": ("Where is the headquarters of the International Court of Justice (ICJ) located?", ["The Hague (Netherlands)", "Geneva (Switzerland)", "Vienna (Austria)", "Paris (France)"], "The ICJ is headquartered at the Peace Palace in The Hague, Netherlands."),
    "g25": ("Who has been appointed as the Chairman of the 16th Finance Commission of India?", ["Dr. Arvind Panagariya", "N.K. Singh", "Y.V. Reddy", "Raghuram Rajan"], "Former NITI Aayog Vice-Chairman Dr. Arvind Panagariya was appointed Chairman of the 16th Finance Commission."),

    # --- COMPUTER (c1..c20) ---
    "c1": ("Which high-speed memory inside the CPU temporarily holds instructions and data currently being executed?", ["Register", "Hard Disk (HDD)", "ROM", "Optical Disc"], "Registers are the fastest memory located directly inside the CPU."),
    "c2": ("Which of the following is a non-volatile memory whose data is retained even when power is turned off?", ["EEPROM", "SRAM", "DRAM", "Cache Memory"], "ROM types (such as EEPROM and Flash) are non-volatile; RAM and Cache are volatile."),
    "c3": ("1 Terabyte (TB) is equal to:", ["1024 Gigabytes (GB)", "1024 Megabytes (MB)", "1000 Kilobytes (KB)", "1024 Petabytes (PB)"], "1 TB = 1024 GB."),
    "c4": ("When a computer is powered on, what is the process called in which the BIOS checks hardware components?", ["POST (Power-On Self-Test)", "Defragmentation", "Spooling", "Paging"], "During booting, BIOS runs POST to verify RAM, keyboard, and hardware."),
    "c5": ("On which layer of the OSI model do IP addressing and routing take place?", ["Network Layer", "Data Link Layer", "Transport Layer", "Physical Layer"], "Layer 3 (Network Layer) handles IP addressing and packet routing."),
    "c6": ("Which protocol is used for sending emails?", ["SMTP", "POP3", "IMAP", "SNMP"], "SMTP (Simple Mail Transfer Protocol) sends emails, while POP3 and IMAP retrieve them."),
    "c7": ("Which default port number does HTTPS use?", ["443", "80", "21", "25"], "HTTP uses port 80, HTTPS uses 443, FTP uses 20/21, and SMTP uses 25."),
    "c8": ("What translates human-readable domain names (like ssc.gov.in) into IP addresses?", ["DNS (Domain Name System)", "DHCP", "ARP", "NAT"], "DNS resolves domain names into IP addresses."),
    "c9": ("Which cyberattack involves impersonating a legitimate institution (like a bank) via fake emails or websites to steal passwords and OTPs?", ["Phishing", "Firewall", "Encryption", "Backup"], "Phishing is a social engineering attack to steal sensitive credentials."),
    "c10": ("Malware that disguises itself as legitimate, useful software to trick users into installing it is called:", ["Trojan Horse", "Worm", "Adware", "Cookie"], "A Trojan Horse masquerades as legitimate software."),
    "c11": ("What is the shortcut key to 'Center Align' selected text in MS Word?", ["Ctrl + E", "Ctrl + C", "Ctrl + J", "Ctrl + R"], "Ctrl + E = Center, Ctrl + L = Left, Ctrl + R = Right, Ctrl + J = Justify."),
    "c12": ("Which shortcut key is used to insert a 'Hyperlink' in MS Word?", ["Ctrl + K", "Ctrl + H", "Ctrl + L", "Ctrl + M"], "Ctrl + K inserts a hyperlink (Ctrl + H opens Replace)."),
    "c13": ("All formulas in MS Excel begin with which symbol?", ["=", "#", "@", "$"], "Every Excel formula starts with an equals (=) sign."),
    "c14": ("In MS Excel, if cells A1 to A5 contain 10, 20, 'ABC', 30, 40 respectively, what will `=COUNT(A1:A5)` return?", ["4", "5", "3", "#VALUE!"], "COUNT() counts only numeric cells. There are 4 numbers."),
    "c15": ("Which symbol is used in MS Excel to create an 'Absolute Reference' (e.g., $A$1)?", ["$", "%", "&", "!"], "The dollar ($) symbol locks row and column references."),
    "c16": ("What is the shortcut key to start a slideshow from the current slide in MS PowerPoint?", ["Shift + F5", "F5", "Ctrl + F5", "Alt + F5"], "F5 starts from the beginning; Shift + F5 starts from the current slide."),
    "c17": ("Which translator program converts the entire High-Level Language source code into machine code at once?", ["Compiler", "Interpreter", "Assembler", "Linker"], "A Compiler translates the entire program at once, whereas an Interpreter translates line by line."),
    "c18": ("What is the binary equivalent of the decimal number (25)₁₀?", ["(11001)₂", "(10101)₂", "(11010)₂", "(10011)₂"], "16 + 8 + 0 + 0 + 1 = 25 ⇒ (11001)₂."),
    "c19": ("Which input device is used in banks to read special magnetic-ink characters printed at the bottom of cheques?", ["MICR", "OMR", "OCR", "BCR"], "MICR (Magnetic Ink Character Recognition) is used for cheque processing."),
    "c20": ("In which network topology are all computers connected to a central device (Hub or Switch)?", ["Star Topology", "Bus Topology", "Ring Topology", "Mesh Topology"], "In Star Topology, all nodes connect to a central Hub/Switch.")
}


def main():
    # Build hi_opt -> en_opt lookup per question ID using original unshuffled lists
    orig_lookup = {}
    for q in MATHS_QUESTIONS + REASONING_QUESTIONS + GA_QUESTIONS + COMPUTER_QUESTIONS:
        orig_lookup[q["id"]] = q["options"]

    json_path = os.path.join(ROOT, "mocks", "mock_01.json")
    js_path = os.path.join(ROOT, "mocks", "mock_01.js")
    with open(json_path, "r", encoding="utf-8") as f:
        mock = json.load(f)

    translated_count = 0
    for sec in mock["sections"]:
        for q in sec["questions"]:
            qid = q["id"]
            if qid in EN_DATA:
                q_en, orig_opts_en, exp_en = EN_DATA[qid]
                orig_opts_hi = orig_lookup[qid]
                hi_to_en = dict(zip(orig_opts_hi, orig_opts_en))
                q["question_en"] = q_en
                q["options_en"] = [hi_to_en[opt] for opt in q["options"]]
                q["explanation_en"] = exp_en
                translated_count += 1

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(mock, f, ensure_ascii=False, indent=2)

    with open(js_path, "w", encoding="utf-8") as f:
        f.write("window.AVADESH_MOCKS = window.AVADESH_MOCKS || [];\n")
        f.write("window.AVADESH_MOCKS.push(")
        json.dump(mock, f, ensure_ascii=False)
        f.write(");\n")

    print(f"SUCCESS: Added bilingual English translations to {translated_count} questions (+ 45 English section = 150 total).")


if __name__ == "__main__":
    main()
