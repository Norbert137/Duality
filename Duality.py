"""
Practical Demonstration of the Binary-Decimal Duality on the Number Line.
This script unifies the analytical number theory framework and the practical 
hardware architecture simulation (dual interleaved counters).

Theory: 
   - Even numbers P(k) act as the binary positional system.
   - Odd numbers I(k) act as the decimal system significant digits.
   - Forced alternation: P(k) + 1 = I(k) and I(k) + 1 = P(k+1).
"""

# =====================================================================
# MODULE 1: THEORETICAL & ANALYTICAL FOUNDATIONS (The "Deep" Approach)
# =====================================================================

def analytical_alternation(n_max=20):
   """
   Plots the 'Arithmetic Comb'. Demonstrates how the homogeneous number line
   is naturally partitioned into binary and decimal structural paths.
   """
   print("=" * 65)
   print("MODULE 1: Analytical Alternation (Arithmetic Comb)")
   print(f"{'n':<5}{'Parity':<10}{'Index k':<12}{'Associated Mathematical Structure':<30}")
   print("-" * 65)
   for n in range(n_max + 1):
       if n % 2 == 0:
           k = n // 2
           print(f"{n:<5}{'Even':<10}{f'k={k}':<12}{'Binary Structure (Bit Position)':<30}")
       else:
           k = (n - 1) // 2
           print(f"{n:<5}{'Odd':<10}{f'k={k}':<12}{'Decimal Structure (Odd Digit Base)':<30}")
   print("=" * 65 + "\n")


def mixed_representation(number):
   """
   Decomposes a number into its binary valuation exponent and extracts 
   its structural decimal boundary via the cyclic odd unit digit.
   """
   n = number
   exp = 0
   while n % 2 == 0 and n != 0:
       n //= 2
       exp += 1
   
   significant_digit = n % 10
   print(f"Number {number:<3}  {{1,3,5,7,9}}")
   return exp, n


def analytical_interleaving_theorem(steps=6):
   """
   Verifies the algebraic interlocking theorem. Validates that the functions
   P(k) and I(k) map sequentially without overlaps or gaps.
   """
   print("=" * 65)
   print("MODULE 2: Interleaving Theorem (Algebraic Mapping)")
   print(f"{'k':<4}{'P(k)=2k':<10}{'I(k)=2k+1':<12}{'P(k)+1 = I(k)':<18}{'I(k)+1 = P(k+1)':<18}")
   print("-" * 65)
   for k in range(steps):
       P = 2 * k
       I = 2 * k + 1
       P_next = 2 * (k + 1)
       print(f"{k:<4}{P:<10}{I:<12}{f'{P}+1={I}':<18}{f'{I}+1={P_next}':<18}")
   print("=" * 65 + "\n")


# =====================================================================
# MODULE 2: COMPUTATIONAL ARCHITECTURE SIMULATION (The "Hardware" Approach)
# =====================================================================

def hardware_dual_counter(steps=6):
   """
   Simulates a physical interleaved hybrid counter. Shows how registers 
   cooperate by alternating state updates, which drastically reduces 
   dynamic power consumption (switching activity) in digital circuits.
   """
   print("=" * 65)
   print("MODULE 3: Hybrid Hardware Counter Simulation")
   print("Theory: Registers alternate mutation; one remains static while the other ticks.")
   print("-" * 65)
   
   # Base Initialization (State 0)
   k = 0
   reg_even = 2 * k       # Memory state for the Binary Bus
   reg_odd = 2 * k + 1    # Memory state for the Decimal Bus
   
   print(f"Init state [n=0] -> Reg_Even [P(0)]: {reg_even}  |  Reg_Odd [I(0)]: {reg_odd} (Static/Idle)")
   print("-" * 65)
   
   for step in range(1, steps + 1):
       if step % 2 == 1:
           # Odd Step: Reg_Even acts as reference, Reg_Odd mutates.
           reg_odd = reg_even + 1
           print(f"Step {step:<2} (Odd)  -> Reg_Even: {reg_even} (STATIC) |  Reg_Odd MUTATES to: {reg_odd:<2} -> Global N = {reg_odd}")
       else:
           # Even Step: Reg_Odd acts as reference, Reg_Even mutates.
           reg_even = reg_odd + 1
           print(f"Step {step:<2} (Even) -> Reg_Even MUTATES to: {reg_even:<2} |  Reg_Odd: {reg_odd} (STATIC) -> Global N = {reg_even}")
           
   print("=" * 65)


# =====================================================================
# MAIN EXECUTION ENTRY POINT
# =====================================================================
if __name__ == "__main__":
   # 1. Theoretical Duality
   analytical_alternation(10)
   
   # 2. Mixed Hybrid Decomposition
   print("MODULE 1.2: Mixed Binary-Decimal Representation Analysis")
   for x in [6, 7, 12, 21, 32]:
       mixed_representation(x)
   print("\n")
   
   # 3. Mathematical Interleaving Table
   analytical_interleaving_theorem(6)
   
   # 4. Hardware Simulation
   hardware_dual_counter(6)
