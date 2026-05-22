# gpa_calculator.py - Client 15

def find_gpa_metrics(score_input):
    # Core university standard dictionary lookup system bounds
    if score_input >= 70: return 'A', 5
    elif score_input >= 60: return 'B', 4
    elif score_input >= 50: return 'C', 3
    elif score_input >= 45: return 'D', 2
    elif score_input >= 40: return 'E', 1
    else: return 'F', 0

def run_gpa_processor():
    print("■■■■■")
    print("Student Academic GPA Calculation Ledger")
    print("■■■■■")
    
    summary_list = []
    
    while True:
        c_code = input("Enter academic course label name (or type 'quit' to finalize): ").strip()
        if c_code.lower() == 'quit':
            break
            
        try:
            score_data = float(input(f"Enter numeric score points for {c_code}: "))
            unit_weight = int(input(f"Enter the numerical credit units for {c_code}: "))
            
            letter, scale_points = find_gpa_metrics(score_data)
            
            # Save into clean data maps
            summary_list.append({
                'id_tag': c_code,
                'mark_val': score_data,
                'letter_grade': letter,
                'unit_val': unit_weight,
                'points': scale_points
            })
            print("Course log added successfully.\n")
            
        except ValueError:
            print("Data format mismatch error. Remember score is decimal and units are integers.\n")
            
    if len(summary_list) == 0:
        print("No metrics entered into terminal runtime loop records.")
        return
        
    total_units_sum = 0
    total_points_earned = 0
    
    for row in summary_list:
        total_units_sum = total_units_sum + row['unit_val']
        total_points_earned = total_points_earned + (row['unit_val'] * row['points'])
        
    calculated_gpa = total_points_earned / total_units_sum
    
    print("\nCourse Code\t\tScore\t\tGrade\t\tUnits")
    print("-----------------------------------------------------------------")
    for row in summary_list:
        print(f"{{row['id_tag']}}\t\t{{row['mark_val']}}\t\t{{row['letter_grade']}}\t\t{{row['unit_val']}}")
    print("-----------------------------------------------------------------")
    print(f"Total Registered Credit Units: {total_units_sum}")
    print(f"Cumulative GPA Final Outcome: {calculated_gpa:.2f}")

if __name__ == '__main__':
    run_gpa_processor()
