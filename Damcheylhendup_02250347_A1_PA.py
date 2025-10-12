import urllib.request as request

def perfect_number_sum(start, end):
    
    def is_perfect(num):
        if num < 2:
            return False
        divisors = [i for i in range(1, num) if num % i == 0]
        return sum(divisors) == num
    
    perfects = [n for n in range(start, end + 1) if is_perfect(n)]
    return sum(perfects), perfects

# ---------------------- FUNCTION 2 ----------------------
def weight_converter(value, direction):
    
    if direction.upper() == 'K':
        return round(value * 2.205, 2)
    elif direction.upper() == 'P':
        return round(value / 2.205, 2)
    else:
        raise ValueError("Invalid conversion type. Use 'K' or 'P'.")

# ---------------------- FUNCTION 3 ----------------------
def vowel_counter(text):
    
    vowels = "aeiouAEIOU"
    count = sum(1 for ch in text if ch in vowels)
    return count

# ---------------------- FUNCTION 4 ----------------------
def average_and_range(numbers):
    
    avg = sum(numbers) / len(numbers)
    rng = max(numbers) - min(numbers)
    return round(avg, 2), rng

# ---------------------- FUNCTION 5 ----------------------
def string_reverser(text):
    
    reversed_text = text[::-1]
    word_count = len(text.split())
    return reversed_text, word_count

# ---------------------- FUNCTION 6 ----------------------
def Specific_Word_Counter(url = "https://gist.github.com/konrados/a1289ade329ac6f4598ebf5ee3dbcb3c"):             
    word_list = ["is", "are", "has", "have"]            
    respond = request.urlopen(url)                   
    read_text = respond.read().decode('utf-8').lower()            
    words = read_text.split()                
    print(f"For the url: {url}")
    for word in word_list:
        count = words.count(word)
        print(f"\'{word}\': {count}, ")

# ---------------------- MAIN PROGRAM ----------------------
def main():
    while True:
        print("\n=== Python Functions Menu ===")
        print("1. Perfect Number Sum Calculator")
        print("2. Weight Unit Converter")
        print("3. Vowel Counter")
        print("4. Average and Range Finder")
        print("5. String Reverser with Word Count")
        print("6. Specific Word Counter (from online text file)")
        print("0. Exit")

        choice = input("\nEnter your choice (1-7): ")

        if choice == '0':
            print("Exiting program. Goodbye!")
            break

        elif choice == '1':
            try:
                start = int(input("Enter start of range: "))
                end = int(input("Enter end of range: "))
                total, perfects = perfect_number_sum(start, end+1)
                
                print(f"sum of range {start} to {end} is {total}")
                print(f"Perfect numbers: {perfects}")
                print(f"Sum of perfect numbers: {total}")
            except ValueError:
                print("Please enter valid integers.")

        elif choice == '2':
            try:
                value = float(input("Enter weight value: "))
                direction = input("Convert (K for kg→lb, P for lb→kg): ").strip().upper()
                result = weight_converter(value, direction)
                if direction == 'K':
                    print(f"{value} kilograms = {result} pounds")
                else:
                    print(f"{value} pounds = {result} kilograms")
            except ValueError as e:
                print(e)

        elif choice == '3':
            text = input("Enter text: ")
            print(f"Number of vowels: {vowel_counter(text)}")

        elif choice == '4':
            try:
                n = int(input("How many numbers do you want to enter? "))
                numbers = []
                for i in range(n):
                    num = int(input(f"Enter number {i+1}: "))
                    numbers.append(num)
                average, rng = average_and_range(numbers)
                print(f"Average: {average}, Range: {rng}")
                perfect_number = perfect_number_sum(min(numbers), max(numbers))[0]
                print(f"perfect_number_sum: {perfect_number} ")
            except ValueError:
                print("Invalid input! Please enter numeric values.")

        elif choice == '5':
            text = input("Enter a string: ")
            reversed_text, count = string_reverser(text)
            print(f"Reversed string: {reversed_text}")
            print(f"Word count: {count}")

        elif choice == '6':
            print("Fetching and counting specific words from online text file...")
            result = Specific_Word_Counter()
            print(result)

        else:
            print("Invalid choice! Please enter a number from 0 to 6.")

        cont = input("\nDo you want to continue? (y/n): ").lower()
        if cont != 'y':
            print("Exiting program. Goodbye!")
            break

# ---------------------- RUN PROGRAM ----------------------
if __name__ == "__main__":
    main()