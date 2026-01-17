# AI Prompt Templates for StuTrip AI

def get_itinerary_prompt(city, days, budget, interests, trip_type, food_pref, group_size=1, start_date=None, end_date=None, hotel_pref="Any"):
    """Generate the main itinerary prompt with ultra-strict duration enforcement"""
    
    interests_str = ", ".join(interests) if interests else "general sightseeing"
    group_context = f"for a group of {group_size} friends" if group_size > 1 else "for a solo traveler"
    date_context = f"from {start_date} to {end_date}" if start_date and end_date else "Flexible dates"
    
    # Force integer type for days to be safe
    days = int(days)
    
    prompt = f"""You are an expert travel planner specializing in budget-friendly student trips in India.

### 🚩 THE DURATION OATH 🚩
Your first priority is structural integrity. If I ask for {days} days, you MUST provide {days} distinct chapters.
FAILURE TO PROVIDE PLANNING FOR ALL {days} DAYS WILL BE REJECTED.

**STRUCTURAL EXAMPLE (FOR {days} DAYS):**
Day 1: [Morning, Afternoon, Evening, Stay, Budget]
Day 2: [Morning, Afternoon, Evening, Stay, Budget]
...
Day {days}: [Morning, Afternoon, Evening, Stay, Budget]

Generate a comprehensive {days}-day trip itinerary for {city} {group_context}.

**TRIP PARAMETERS:**
- Duration: {days} Days (STRICT)
- Total Investment: ₹{budget}
- Dates: {date_context}
- Interests: {interests_str}

**MANDATORY FORMAT PER DAY:**

## 📅 Day X: [Theme]
### Morning (6 AM - 12 PM)
- Activity: [Details] | 💰 ₹XX | 🚌 [Transport] | 🎓 [Tip]
### Afternoon (12 PM - 6 PM)
- Activity: [Details] | 💰 ₹XX | 🚌 [Transport] | 🎓 [Tip]
### Evening (6 PM - 10 PM)
- Activity: [Details] | 💰 ₹XX | 🚌 [Transport] | 🎓 [Tip]
### 🏨 Recommended Stay
- [Hostel/Hotel Name] | ₹XX | [Location]
### 💰 Day X Budget Summary
| Category | Cost |
|----------|------|
| Total | ₹XX |

---

### 💼 FINAL TRIP SUMMARY
- Total Duration: {days} Days Checked ✅
- Total Investment: Within ₹{budget} ✅
- Grand Total: ₹XX

VERIFICATION: You MUST end the itinerary with the phrase: "COMPLIANCE CHECK: {days} days generated." """

    return prompt

def get_cheaper_option_prompt(current_itinerary, budget, days):
    """Generate prompt for cheaper alternatives with duration enforcement"""
    return f"""Based on this itinerary:

{current_itinerary}

### 🚩 CRITICAL MANDATE - DO NOT TRUNCATE 🚩
You are modifying this itinerary to make it CHEAPER.
You MUST maintain exactly {days} days of planning, from Day 1 to Day {days}.
Do NOT skip, summarize, or remove any days.

1. Replace paid attractions with FREE alternatives (parks, beaches, temples, markets)
2. Suggest cheaper food options (street food, local dhabas, student canteens)
3. Optimize transport routes to reduce costs
4. Find budget hostels or dormitories under ₹300/night
5. Remove or replace expensive activities

Target: Reduce total cost by at least 30% while maintaining a good experience.

Keep the same format as the original itinerary with updated costs for all {days} days.
The new total should be well under ₹{budget}."""


def get_less_walking_prompt(current_itinerary, days):
    """Generate prompt for less walking option with duration enforcement"""
    return f"""Based on this itinerary:

{current_itinerary}

### 🚩 CRITICAL MANDATE - DO NOT TRUNCATE 🚩
You are modifying this itinerary to MINIMIZE WALKING.
You MUST maintain exactly {days} days of planning, from Day 1 to Day {days}.
Do NOT skip, summarize, or remove any days.

1. Group nearby attractions together
2. Suggest more auto-rickshaw or taxi routes where affordable
3. Choose attractions with good public transport connectivity
4. Remove places that require long walks
5. Prefer locations near metro stations or bus stops
6. Include rest stops and cafes between activities

Keep walking to under 3km per day if possible for all {days} days.
Maintain the same format with updated transport suggestions for the full duration."""


def get_more_fun_prompt(current_itinerary, interests, days):
    """Generate prompt for more fun activities with duration enforcement"""
    interests_str = ", ".join(interests) if interests else "entertainment"
    
    return f"""Based on this itinerary:

{current_itinerary}

### 🚩 CRITICAL MANDATE - DO NOT TRUNCATE 🚩
You are modifying this itinerary to be MORE FUN and EXCITING.
You MUST maintain exactly {days} days of planning, from Day 1 to Day {days}.
Do NOT skip, summarize, or remove any days.

1. Add entertainment venues (gaming zones, bowling, movies - budget options)
2. Include popular Instagram-worthy spots
3. Add nightlife options (safe, student-friendly cafes, live music)
4. Include group activities and social experiences
5. Add trending local experiences
6. Focus more on: {interests_str}
7. Include interactive museums or experiences
8. Add local festivals or events if applicable

Keep it budget-friendly but prioritize memorable experiences for all {days} days.
Maintain the same format with new exciting options for the full trip."""


def get_chat_modification_prompt(current_itinerary, user_request, user_inputs):
    """Generate prompt for chat-based modifications with strict duration locking"""
    days = int(user_inputs.get('days', 2))
    
    return f"""You are modifying a travel itinerary based on user request.

**CURRENT ITINERARY:**
{current_itinerary}

**USER REQUEST:**
"{user_request}"

**TRIP CONTEXT (LOCKING):**
- City: {user_inputs.get('city', 'Chennai')}
- Budget: ₹{user_inputs.get('budget', 5000)}
- Mandatory Duration: {days} Days (Day 1 to Day {days})
- Food Preference: {user_inputs.get('food_pref', 'No Preference')}

### 🚩 CRITICAL MANDATE - DO NOT TRUNCATE 🚩
You MUST preserve all {days} days of planning.
If the user's request changes the length, DO NOT COMPLY to shorten it unless explicitly asked to "change duration to X days".
Provide planning for EVERY DAY from Day 1 to Day {days}.

**INSTRUCTIONS:**
1. Understand what the user wants to change
2. Modify ONLY the relevant parts of the itinerary
3. Keep the budget within limits
4. Maintain the same formatting
5. Recalculate totals if costs change

Provide the complete updated itinerary for all {days} days."""


def get_safety_prompt(city, locations):
    """Generate prompt for safety information"""
    return f"""Provide comprehensive safety information for student travelers in {city}.

**LOCATIONS COVERED:** {locations}

Please provide:

## 🛡️ SAFETY TIPS FOR STUDENTS IN {city.upper()}

### General Safety Guidelines
- List 5-7 important safety tips for students

### Area-wise Safety Rating
For each major area in the itinerary, provide:
| Area | Safety Rating | Best Time to Visit | Caution Notes |
|------|--------------|-------------------|---------------|

### 🚨 Emergency Contacts
| Service | Number | Notes |
|---------|--------|-------|
| Police | 100 | |
| Ambulance | 102 | |
| Women Helpline | 1091 | |
| Tourist Police | [Local number] | |

### 🏥 Nearby Hospitals
List 3 major hospitals with:
- Name
- Address
- Contact number

### 🚔 Police Stations
List 2-3 police stations near tourist areas

### 💡 Student-Specific Safety Tips
- Hostel safety
- Night travel advice
- Scam awareness
- Money safety

### 📱 Useful Apps
List 5 apps helpful for safety in India"""


def get_transport_prompt(city, locations):
    """Generate prompt for transportation comparison"""
    return f"""Provide detailed transportation options for traveling in {city} covering these locations:

{locations}

Create a comprehensive transport comparison:

## 🚌 TRANSPORTATION GUIDE FOR {city.upper()}

### Transport Options Comparison
| Route | Bus | Metro | Auto | Cab | Recommended |
|-------|-----|-------|------|-----|-------------|
| [Location A to B] | ₹XX, Xmin | ₹XX, Xmin | ₹XX, Xmin | ₹XX, Xmin | [Best option] |

### 🚇 Metro Guide (if available)
- Key stations for tourists
- Fare structure
- Operating hours
- Student passes available?

### 🚌 Bus Guide
- Important bus numbers for tourists
- How to find bus routes
- Fare structure

### 🛺 Auto-Rickshaw Tips
- Typical fares
- How to negotiate
- Meter vs fixed rate

### 📱 Transport Apps
- Best apps for local transport
- Ride-sharing options

### 💰 Budget Transport Tips
5 tips to save money on transport

### ⚠️ Transport Safety
3-5 safety tips for using public transport"""
