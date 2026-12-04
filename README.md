# Python Learning Journey 🚀

Daily Python practice repository by Muskan.

### 📅 Day 1: Variables & print() function

**What I Learned:**
- `print()` ka use screen par output dikhane ke liye hota hai.
- Python case-sensitive language hai (hamesha lowercase `print` likhna zaroori hai).
- **Variables:** Data store karne wale dabbe hote hain (jaise `name = "muskan"`, `age = 20`).
- Multiple variables aur text ko commas se separate karke ek line mein print karna.

*Code file:* `lesson1.py`
---

### 📅 Day 2: what I learn next this./ Data Types & type() function

**Key Learnings:**
- **Data Types:**
  - `str` (String): Quotes ke andar ka text (e.g., `"Muskan"`, `"Agra"`)
  - `int` (Integer): Poora number bina decimal ka (e.g., `20`, `10`)
  - `float`: Decimal / dashamlaw wala number (e.g., `5.5`)
- **`type()` Function:** Variable ke andar kis type ka data hai, yeh pata karne ke liye (e.g., `type(naam)` gives `<class 'str'>`).
- **Calculations:** Variables ke sath math operations direct `print()` mein kar sakte hain (e.g., `age + 5`).

*Code file:* `variables_and_print_part 2.py`


# 📅 day 3:🐍 Python Learning Journey 

Aaj maine Python ke core fundamental concepts seekhe aur practice kiye:

### 📌 Key Learnings
1. **Variables & DRY Concept:**
   - Agar 10 jagah "Muskan" use karna hai, toh har jagah type karne ke bajaye ek variable `name = "Muskan"` banana chahiye.
   - Naam change karna ho toh sirf ek line mein badlo, baaki sab apne aap update ho jayega.

2. **User Input (`input()`):**
   - Program ko dynamic banane aur user se data poochne ke liye `input()` ka use hota hai.

3. **Data Types:**
   - Text (`str` - String)
   - Numbers (`int` - Integer, jaise 20)
   - Decimals (`float`, jaise 20.5)
   - True/False (`bool` - Boolean)

4. **Typecasting & TypeError:**
   - Python mein text aur number direct add nahi ho sakte (`TypeError: can only concatenate str (not "int") to str`).
   - Text ko number banane ke liye `int()` use kiya jata hai.

5. **Comments (`#`):**
   - Code ke beech notes likhne ke liye jo Python ignore karta hai.

 # 📅 day 4:🐍 Python Learning Journey  
### key learnings
-Today i learn number and calculation , airthmetic operators, and talking number input from users.
1. `int` : (poora number hota hai , like 10,5,6,-5)`float` : decimal number hota hai , like 2.3, 0.7
2. **basic operators:** `+` (add) , `-` (minus), `/` (divide- isme answer hamesha decimals mai aata hai means `float` mai) `*` (multiply).
3. **Special operators:** `//` (floor division- yee bina decimal ke answer aata hai) `%`(modulus- yee divide ke daab bacha hua part reminder deta hai) `**`(power- number ko khud se kitni bar multiply krna hai , like 6**2= 36)
4. **User input with `int()`:** `input()`always text (`str`)leta hai , isliye calculation krne ke liye `int()`lena hota hai input ke baad like, `a = int(a)` laga kr usse number mai convert kr dete hain.
*Code file:* `day04_number_and-calculation.py`

# 📅 Day 5: Python Learning Journey
Today i practiced making a shopping and finding errors in python.
(**`shopping bill`**): first every item ks total bill nikala like, total = price * quantity
then, saree item ke total ko appas mai add (+)kr kr final bill ready ho gaya .
(**`debugging`**): (Name error , type error & syntax error)
1.  name error tab aata hai jab , variable ka naam galat yaa undefined ho..**`like example`** `total = price * quantity  print(totel)` 
2. `Type error:` incomptible data ke saath operation ho `example`- `age = "20" result = age + 5`
3. `Syntax error:` code likhne ke rules mai mstake `example` - price = 100
quantity = 2
total = price * quantity
print("Total:", total
(**`String multiplication:`**) 
"5" * 2 krne se 2 times 5likh jata hai means `"5" *2 = 55`
*Code file:* `day05_shopping-and_debugging .py`

# 📅 Day 6: Data Types & Type Conversion Practice

Today I practiced numbers, strings, type conversion (`int()`, `float()`, `round()`), and common errors in Python.

### 📌 Key Learnings

* **Addition vs String Concatenation:** Numbers (`5 + 5 = 10`) add hote hain, jabki quoted numbers/strings (`"5" + "5" = "55"`) aapas mein jud jaate hain.
* **String Repetition:** `"Hi" * 3` karne se string 3 baar repeat hoti hai (`HiHiHi`).
* **Type Conversion (`int()` & `float()`):**
  1. `int("10")` string ko whole number (`10`) mein badalta hai.
  2. `float("10.5")` string ko decimal number (`10.5`) mein badalta hai.
  3. Decimal par `int(12.9)` lagane se decimal hat jaata hai (`12`), jabki `round(12.9)` nearest whole number deta hai (`13`).
* **Errors Practiced (`ValueError` & `TypeError`):**
  1. `ValueError` tab aata hai jab conversion ke liye galat value di jaye—jaise `int("15.5")` ya `int("hello")`.
  2. `TypeError` tab aata hai jab alag-alag data types ko milaya jaye—jaise `"10" + 5`.

*Code file:* `day06_data_types_practice.py`
