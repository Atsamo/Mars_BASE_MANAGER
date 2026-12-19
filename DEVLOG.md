# Development log

One entry per work session, written by me at the end of the session, in my own words.

```
## Session N - YYYY-MM-DD (duration)
**Goal:**
**What I did:**
**What went wrong / what I learned:**
**Tests passing:** xx / 47
**Next time:**
```

---

## Session 1 - 2026-11-28

**Goal:** install the tools, run the project for the first time.

**What I did:** I installed the github for desktop and created a github account, I installed the c compiler from the powershell and i installed VS code.

**What went wrong / what I learned:** When i was using the command  pip install -r requirements.txt, the .\build.bat and python -m pytest, the first command did not work. I realised i needed to use py -m before writing the pip install -r requirements.txt.

**Tests passing:** 5 / 47

**Next time:** I will be working on the crew.py code to manage the crew.

## Session 2 - 2026-11-28 to 2026 - 12 - 1

## Session 2.1 - 2026-11-28

**Goal:** Create the function Load_crew , so it can create the crew

**What I did:** I created the function so that it can read through crew.csv , skips the header and empty lines, and return a list of dictionaries giving information on each member.

**What went wrong / what I learned:** the starting code i built returned a single dictionary and not a list. A value error was also encountered  becuase i wanted to convert a string to a float. I had to change crew = {} to crew= [] in the marsbase/crew.py line 34. I also learnt the function of  fields = line.strip().split(",") , which cleaned all spaces in the string and splited it into a list and each element ends where there was a "," in the string due to split.

**Tests passing:** 6 / 47, (1 / 10 for Session 2)

**Next time:** I will be working on the crew.py code to find a crew member and his role.

## Session 2.2 - 2026-11-29

**Goal:** Create the function find_member , so it can create the find a particular member of the crew.

**What I did:** I created the function so that it can find if some one is in the crew with his / her name and if yes it will give his role else it returns None.

**What went wrong / what I learned:**  The starting code for the function could not match the names clearly. This was becuase i ommited the .lower() in marsbase/crew.py line 50 and 52. I learnt the use of a new built-in string method .lower() to make all letters in a string small. I also encountered and error becuase i returned a string instead of returning the whole dictionary in marsbase/crew.py line 53. 

**Tests passing:** 7 / 47, (2 / 10 for Session 2)

**Next time:** I will be working on the crew.py code to add a new crew member to the crew at the end of the list.

## Session 2.3 - 2026 - 11 - 30

**Goal:** Create the function add_member , so that it can add an astronaut at the end of the crew.

**What I did:** I created the function so that it can add an astronaut to the end of the crew and display it and if you dont add a name, it will raise an error.

**What went wrong / what I learned:** The starting code i  built for the function did not return the crew becuase i forgot the return statement. Also the code returned the whole crew list instead of the newly appended astronaut which caused an error during the testing. Also the code did not remove the spaces when appending the new member name. I learned that python is really sensitive when it comes to strings and that even a space can cuase an error in the code.

**Tests passing:** 11 / 47, (6 / 10 for Session 2)

**Next time:** I will be working on the crew.py code to remove a member for the crew and raise an error if his name is not there.

## Session 2.4 - 2026 - 12 - 01

**Goal:** Create the function remove_member , so that you can remove an astronaut from the crew.

**What I did:** I created the function so that it can remove an astronuat from the crew using his or her name and raise an error if his name is not there.

**What went wrong / what I learned:** The function could not delete the astronaut becuase it did not take the right range in the remove_member function. Also i noticed i used the return out of the for loop making the loop to repeat with a shorter list that before. Also i returned the whole crew instead of returning the removed astronuat. I learnt that before starting an exercise i should read and try to focus well on what is required. I also learnt to focus well on loops as they easily give errors when you mess up with range(). My mentor also helped me during the debuging process.

**Tests passing:** 12 / 47, (7 / 10 for Session 2)

**Next time:** I will be working on the crew.py code to control the consumption of resources per day.

## Session 2.5 - 2026 - 12 - 01

**Goal:** Create the function crew_daily_needs to manage the crews consumption of resources per day

**What I did:** I created the function so that it can take the sum for each astronaut consumption and give a global consumption of each resource for the whole day.

**What went wrong / what I learned:** The function i wrote is supposes to use a formula that for a given resource, total consumption = sum over ( astronaut consumption * rateof consumption of resource per day per person). As expected the code didn't portray any error. I learnt the efficiency of loops and that dictionaries are very important for a programer.

**Tests passing:** 15 / 47, (10 / 10 for Session 2)

**Next time:** I will be working on a completely different part of the code marsbase\inventory.py.

# Session 3 2026 - 12 - 13 to 2026 - 12 - 16

# Session 3.1 - 2026 - 12 - 13
**Goal:** Create a function Load_inventory to create a dictionary with the resources avialable.

**What I did:** I created the function so that it will read through the inventory.cvs file, it will ignore the header and it will convert each row in an entry for a dictionary called, inventory.

**What I learnt:** 

**Tests passing:** 16 / 47, (1 / 7 for Session 3)

**Next time:** I will be working on inventory.py to create a function which will save the dictionary about the inventory in a CVS file.

# Session 3.2 - 2026 - 12 - 13
**Goal:** Create a function save_inventory to save the dictionary we created in a CVS file.

**What I did:** I created the function which take the dictionary created and converts the entries to lines in a CVS file.

**What I learnt:** I learnt that each time i complete a session idea i clear the raise error added by my mentor or i use the return keyword to return anything required at the end of each function so it would not load an error.

**Tests passing:** 17 / 47, (2 / 7 for Session 3)

**Next time:** I will be working on inventory.py to create a function which will add an amount of a resource to that resource.

# Session 3.3 - 2026 - 12 - 13
**Goal:** Create a function add_inventory to add the amount of a certain resource.

**What I did:** I created the function which takes the dictionary for inventory and increments the amount of a resource by the amount passed to the function.

**WHat I learnt:** I learnt that values of values of keys can be modified in a dictionary like in a list.

**Tests passing:** 18 / 47, (3 / 7 for Session 3)

**Next time:** I will be working on inventory.py to create a function to take an amount from the stock and return the new stock.

# Session 3.4 - 2026 - 12 - 15
**Goal:** Create a function withdraw_stock to withdraw an amount of a certain resource from the stock and return the stock.

**What I did:** I created the function to decrease a certain amount of a resource in the stock after that amount is withdrawn.

**What I learnt:** I learnt that for large functions, the return can be sensitive if the incorrect variable is returned.

**Test passing:**19 / 47, (4 / 7 for Session 3)

**Next time:**  I will create the function to scan through the equipment.cvs and create a list of dictionary for equipments.

# Session 3.5 - 2026 - 12 - 15
**Goal:** Create a function load_equipment to take the lines in equipment.cvs and return a list of dictionaries.

**What I did:** I created the function to read each line of the equipment.cvs then ignores the header and forms a list of dictionaries with the rest.

**What I learnt:** I learnt that 

**Test passing:**20 / 47, (5 / 7 for Session 3)

**Next time:**  I will create the function to return a tuple about the energy used by the various machines.

# Session 3.6 - 2026 - 12 - 16
**Goal:** Create a function daly production to return a tuple concerning the total energy used by machines and total production.

**What I did:** I created the function to read each line of the equipment.cvs then ignores the header and forms a list of dictionaries with the rest.

**What I learnt:** I learnt that if you skip some steps you might end up removing the sense in a code.

**Test passing:**22 / 47, (7 / 7 for Session 3)

**Next time:**  I will be working on the C engine of the code.


# Session 4 - 2026 -12 - 17 to 2026 - 12 - 17

# Session 4.1 - 2026 - 12 - 17
**Goal:** Create the clamp_stock function so that it returns 0 for numbers <0 and returns the number for positive numbers.

**What I did:** I created clamp_stock using C language. Its role is to return 0 for negative numbers and the number itself for positive numbers.

**What I learnt:** I went back to revise most of C basics so that i can continue this part.

**Test passing:**23 / 47, (6 / 11 for Session 4)

**Next time:** I will be working on the function to compute the stock at the end of each day.

# Session 4.2 - 2026 - 12 - 17
**Goal:** Create the simulate_day function to simulate the stock after one day.

**What I did:** I created the function so that it willl return the maximum value between 0 and (stock + what is produced - what is used).

**What I learnt:** I learnt that the function built aabove is a function which behaves like Maximum(0, number). Also the build.bat must be ran before testing so that it actually permits the C file to be used.

**Test passing:** 24 / 47, (7 / 11 for Session 4)

**Next time:** i will work on the function to return the number of days the stock will last.

# Session 4.3 - 2026 - 12 - 17
**Goal:** Create the function days_of_autonomy to find the number of days of autonomy of the stock.

**What I did:** I created the function so that it checks first if more is produced. If its the case it will return -1 meaning  the stock wont run out and else it will return       stock/ (what is used - what is produced)

**What I learnt:** I learnt that you can directly return what is to be computed instead of storing it in a variable before returning which saves memory space and improves spead.

**Test passing:** 25 / 47, (8 / 11 for Session 4)

**Next time:** i will work on the function to simulate if a day is in a dust storm on mars.

# Session 4.4 - 2026 - 12 - 17
**Goal:** Create the function storm_factor to return the storm factor.

**What I did:** The code checks whether a given day will be coverd during a storm so there is a condition stom start<= day < (storm start + storm lenght).

**What I learnt:** The storm starts at storm start so when storm start + storm length arrives, the storm is already over hence for the second part of the comparism, < is used and not <=

**Test passing:** 28 / 47, (11 / 11 for Session 4)

**Next time:** I will work on the C engine for the full simulation.


# Session 5 - 2026 - 12 - 17 to 2026 - 12 - 18

# Session 5.1 - 2026 - 12 - 17
**Goal:** Create the apply_deliveries function.

**What I did:** I created the apply_delivery function so that for every stock which comes in the current stock is adapted. the program first loops through all the number of deliveries planned. It then check if the given day is the day of delivery. Then it increments the resource to be delivered by the amount supplied.

**What I learnt:** I learnt that pointers are used so that the parameters use const so that the function can only read and not modify the arrays. The * are the to serve as pointers to the first element of an array.

**Test passing:** 29 / 47, (1 / 5 for Session 5)

**Next time:** I will be working on the first_day_below function to detect when a given resource falls below a given amount

# Session 5.3 - 2026 - 12 - 17
**Goal:** Create the first_day_below function.

**What I did:** I created the function so that it will scan throught the array containing the consumption for a given resource over the days. When the amount drops below a given threshold it returns that day and exit the loop

**What I learnt:** I leant that the output of a code using return will depend of where the return statement is found.

**Test passing:** 30 / 47, (2 / 5 for Session 5)

**Next time:**  I will be working on the main part of the simulation engine.

# Session 5.2 - 2026 - 12 - 17
**Goal:** Create the simulate function to simulate the life of each resource.

**What I did:** I created the function so that it will loop through the days for a given resource, simulate a day which passed then save the resource to the history. When there is a shortage it will be recorded and the total number of shortages will be counted and returned.

**What I learnt/What went wrong:** I learnt that c is case sensitive and that before ever compiling you must save as its what cuased a certain error in the code.

**Test passing:** 33 / 47, (5 / 5 for Session 5)

**Next time:** I will be working on another python file called alerts.py.

# Session 6 - 2026 - 12 - 17 to

# Session 6.1 - 2026 - 12 - 17
**Goal:** Create the status function to identify thestatus of a resource.

**What I did:**I created the function so that it will take a given days left for the stock and determine if its critical, warning or OK.

**What I learnt/What went wrong:** All went fine when running this function, Basic if elif else blocks where used.

**Test passing:** 40 / 47, (7 / 10 for Session 6)

**Next time:** I will create the builld_alerts.

# Session 6.2 - 2026 - 12 - 17
**Goal:** Create the build_alert function to compute the days of autonomy of a resource.

**What I did:** I use the function core.days_of_autonomy from C to do the calculation and Python takes the descision and returns a list of tuple with the resource,days and status.

**What I learnt/What went wrong:**

**Test passing:**41 / 47, (8 / 10 for Session 4)

**Next time:** I will create the first_shortage function to detext any shortages for a resource.

# Session 6.3 - 2026 - 12 - 17
**Goal:** Create the first_shortage function to return the first function to run out.

**What I did:** I created the first shortage function. It takes a dictionary of dictionaries result and extract everything concerning shortage. Then, it wil set the earliest day to none and earliest resource to none. It will the loop through the resources dictionary so it takes the resources in order. Then it will returnn a tuple (earliest_resource, earliest_day) for the first resource to run out.

**What went wrong:** The code ran correctly.

**Test passing:** 42 / 47, (9 / 10 for Session 6)

**Next time:**I will be working on the format_report function to clearly present the reports.

# Session 6.4 - 2026 - 12 - 17
**Goal:** Create the format_report function.

**What I did:** I created the function so that it will format all the alerts in the form of a table. Basically our function takes tuples procvided , add additional space where required and combine it into a a string to be an entry in the list

**What went wrong:** Everything worked well.

**Test passing:** 43 / 47, (10 / 10 for Session 6)

**Next time:** I wll be working on cli.py for our interactive menu and produce our charts

# Session 7 - 2026 - 12 - 18 to

# Session 7.1 - 2026 - 12 - 18
**Goal:** Create the ask_choice function.

**What I did:** I created the function called ask_choice. This function will run infinitely (due to while true) and will only end if the if block in the while block is true as the code will meet return. It has two parameters; prompt( which is a string) and valid_value which willl durely be a list of strings. So this function is going to check if the answer to prompt by the user falls in valid_values.

**What went wrong:** No bug arised.

**Test passing:** 44 / 47, (1 / 4 for Session 7)

**Next time:** I will be working on the ask_positive number function in the cli.py.

# Session 7.2 - 2026 - 12 - 18
**Goal:** Create the ask_positive_number function.

**What I did:** I created the function called ask_positive_number. This function takes an input prompt which will be a string. Know the answer to that string is turned into a float using float(answer) in a try block and when the answer is >0 it returns the number and when its < = 0 it ask the user for a positive number. It will raise value error if the answer cant be converted to a float.

**What went wrong:** No bug arised.

**Test passing:** 45 / 47, (2 / 4 for Session 7)

**Next time:** Next time i will be working on the main function in the cli.py.

# Session 7.3 - 2026 - 12 - 19
**Goal:** Create the main function.

**What I did:** I created the function main. The main function is the base part of the program. the program willl load the base( the class that was already declared). Then, it prints base loaded. All the predifined 7 functions are stored as values ofdictionary keys from 1 to 7. An infinite loop while True is going to be used. It prints the MENU. We will pass the string "Your choice" and a list of numbers from 1 to 8 but the numbers will be recorded as strings. We will use ask_choice function to take care about asking for input and invalid choices. If the input is 8 it will display goodbye and end, else it will pick the corresponding function in our dictionary using the input as a key and run it. If any error arises it wont crash it would print Error is : ----. where ---- is the error gotten.

**What went wrong:** 

**Test passing:** 47 / 47, (4 / 4 for Session 7)

**Next time:** We have reached our first mile stone of completing thie first 7 sessions.