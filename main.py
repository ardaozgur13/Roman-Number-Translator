roman_number_dict = {
        "I" : 1,
        "V" : 5,
        "X" : 10,
        "L" : 50,
        "C" : 100,
        "D" : 500,
        "M" : 1000,
        "P" : 5000,
    }

control_list = {
        "V" : 5,
        "L" : 50,
        "D" : 500,
    }

# Addition of the numbers
def addition(num):
    result = 0
    for i in range(len(num)):
        if i + 1 < len(num) and roman_number_dict[num[i]] < roman_number_dict[num[i + 1]]:
            result -= roman_number_dict[num[i]]
        else:
            result += roman_number_dict[num[i]]
    return result

def syntax_control(num):
    for i in num:
        if not i in roman_number_dict.keys():
            return False
    return True

def logic_control(num):
    for i in range(len(num)):
        if i + 1 < len(num) and roman_number_dict[num[i]] < roman_number_dict[num[i + 1]]:
            if i + 2 < len(num) and roman_number_dict[num[i + 1]] <= roman_number_dict[num[i + 2]]:
                return False
        else:
            if i + 1 < len(num) and roman_number_dict[num[i]] == roman_number_dict[num[i + 1]]:
                if i + 2 < len(num) and roman_number_dict[num[i + 1]] <= roman_number_dict[num[i + 2]]:
                    if i + 3 < len(num) and roman_number_dict[num[i + 2]] <= roman_number_dict[num[i + 3]]:
                        return False
    return True

def five_logic_control(num):
    for i in range(len(num)):
        if roman_number_dict[num[i]] in control_list:
            for a in range(num.index(roman_number_dict[num[i]]), len(num)):
                if roman_number_dict[num[a]] >= roman_number_dict[num[i]]:
                    return False
    return True

def amount_control(num):
    m_count = 0
    d_count = 0
    c_count = 0
    l_count = 0
    x_count = 0
    v_count = 0
    i_count = 0
    m_status = d_status = c_status = l_status = x_status = v_status = i_status = 0
    for i in range(len(num)):
        if i + 1 < len(num):
            check = num[i]
            match check:
                case "M":
                    m_count += 1
                    def m_control():
                        if m_count == 1 and roman_number_dict[num[i]] < roman_number_dict[num[i + 1]]:
                            return m_count
                        if roman_number_dict[num[i]] > roman_number_dict[num[i + 1]] or num[i] == num[-1]:
                            return m_count
                    m_status = m_control()
                case "D":
                    d_count += 1
                    def d_control():
                        if d_count >= 1:
                            return d_count + 1
                    d_status = d_control()
                case "C":
                    c_count += 1
                    def c_control():
                        if c_count == 1 and roman_number_dict[num[i]] < roman_number_dict[num[i + 1]]:
                            return c_count
                        if roman_number_dict[num[i]] > roman_number_dict[num[i + 1]] or num[i] == num[-1]:
                            return c_count
                    c_status = c_control()
                case "L":
                    l_count += 1
                    def l_control():
                        if l_count >= 1:
                            return l_count
                    l_status = l_control() + 1
                case "X":
                    x_count += 1
                    def x_control():
                        if x_count == 1 and roman_number_dict[num[i]] < roman_number_dict[num[i + 1]]:
                            return x_count
                        if roman_number_dict[num[i]] > roman_number_dict[num[i + 1]] or num[i] == num[-1]:
                            return x_count
                    x_status = x_control() + 1
                case "V":
                    v_count += 1
                    def v_control():
                        if v_count >= 1:
                            return v_count 
                    v_status = v_control() + 1
                case "I":
                    i_count += 1
                    def i_control():
                        if i_count == 1 and roman_number_dict[num[i]] < roman_number_dict[num[i + 1]]:
                            return i_count
                        if roman_number_dict[num[i]] > roman_number_dict[num[i + 1]] or num[i] == num[-1]:
                            return i_count
                    i_status = i_control() + 1
    if m_status > 3 or d_status > 1 or c_status > 3 or l_status > 1 or x_status > 3 or v_status > 1 or i_status > 3:
        return False
    return True

# Main function
def main():
    number = input("Enter the roman number: ").upper()
    if syntax_control(number):    
        if logic_control(number):
            if five_logic_control(number):
                if amount_control(number):
                    result = addition(number)
                else:
                    result = amount_control(number)
            else:
                result = five_logic_control(number)
        else:
            result = logic_control(number)
    else:
        result = syntax_control(number)
    print(result)

# Execute the program
if __name__ == "__main__":
    main()


