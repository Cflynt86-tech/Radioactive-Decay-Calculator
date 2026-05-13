def calculate_decay(initial,half_life, elapsed_time):
    """
    Calculate the remaining quantity of a substance after a certain elapsed time given its initial quantity and half-life.

    Parameters:
    initial (float): The initial quantity of the substance.
    half_life (float): The half-life of the substance in the same time units as elapsed_time.
    elapsed_time (float): The time that has elapsed.

    Returns:
    float: The remaining quantity of the substance after the elapsed time.
    """
    # Calculate the number of half-lives that have passed
    num_half_lives = elapsed_time / half_life
    
    # Calculate the remaining quantity using the formula: remaining = initial * (1/2)^(num_half_lives)
    remaining = initial * (0.5 ** num_half_lives)
    
    return remaining

def main():
    print("Radioactive Decay Calculator")
    print("-" * 35)
    
    initial_quantity = float(input("Enter the initial quantity of the substance: "))
    half_life = float(input("Enter the half-life of the substance in the same units as the elapsed time: "))
    elapsed_time = float(input("Enter the time that has elapsed: "))
    
    remaining_quantity = calculate_decay(initial_quantity, half_life, elapsed_time)
    
    print(f"The remaining quantity of the substance is: {remaining_quantity}")

    print(f"---Results---")
    print(f"Initial Quantity: {initial_quantity}")
    print(f"Remaining Quantity: {remaining_quantity}")
    print(f"Decay Percentage: {(initial_quantity - remaining_quantity) / initial_quantity * 100:.2f}%")
    print(f"Remaining Percentage: {remaining_quantity / initial_quantity * 100:.2f}%")

    print(f"Decay timeline (per half-life):")
    steps = int(elapsed_time / half_life) + 1
    for i in range(steps + 1):
        time = i * half_life
        remaining = calculate_decay(initial_quantity, half_life, time)
        print(f"Time: {time:.2f} units, Remaining Quantity: {remaining:.2f}")
if __name__ == "__main__":
    main()