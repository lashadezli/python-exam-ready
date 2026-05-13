# LEVEL 1: The Boss sets the rule (Minimum Age)
def the_boss(minimum_age):
    # LOGIC 1: Check if the boss is making a legal rule
    # This runs immediately when the program starts!
    if minimum_age < 18:
        raise ValueError("Boss, it is illegal to set the age below 18!")
    print(f"[SETUP] Boss set the VIP age to {minimum_age}.")

    # LEVEL 2: The Rope is placed in front of a function
    def the_rope(function_to_protect):

        # LOGIC 2: Check if we are protecting the right thing
        # This makes sure the @ decorator is only used on functions with "room" in their name.
        if "room" not in function_to_protect.__name__:
            raise NameError("Error: The bouncer can only protect a 'room'!")
        print(f"[SETUP] Bouncer is now standing in front of: {function_to_protect.__name__}")

        # LEVEL 3: The Bouncer checks the customer
        def the_bouncer(customer_name, customer_age):

            # LOGIC 3: The actual runtime check against the customer
            # This is the ONLY part that runs when a customer actually walks up.
            if customer_age >= minimum_age:
                print(f"✅ {customer_name} is {customer_age}. Allowed in!")
                return function_to_protect(customer_name, customer_age)
            else:
                print(f"❌ {customer_name} is {customer_age}. Kicked out!")

        return the_bouncer

    return the_rope


# --- SETTING UP THE CLUB ---

# This works perfectly. (Age 21 is legal, and the function is named "vip_room")
@the_boss(21)
def vip_room(name, age):
    print(f"   -> Welcome to the VIP Lounge, {name}!\n")


# --- THE MIDTERM TEST ---

print("--- OPENING THE DOORS ---")
# Alice is 25, she gets in.
vip_room("Alice", 25)

# Bob is 19. The rule is 21, so the bouncer rejects him.
vip_room("Bob", 19)