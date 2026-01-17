# Utility Helper Functions for StuTrip AI
from datetime import datetime, timedelta


def format_currency(amount):
    """Format amount in Indian Rupees"""
    return f"₹{amount:,.0f}"


def format_date(date):
    """Format date for display"""
    if isinstance(date, str):
        return date
    return date.strftime("%d %b %Y")


def format_date_range(start_date, days):
    """Format date range for trip"""
    end_date = start_date + timedelta(days=days - 1)
    return f"{format_date(start_date)} - {format_date(end_date)}"


def validate_inputs(inputs):
    """Validate user inputs and return errors if any"""
    errors = []
    
    if not inputs.get('city'):
        errors.append("Please select a city")
    
    if not inputs.get('interests') or len(inputs.get('interests', [])) == 0:
        errors.append("Please select at least one interest")
    
    if inputs.get('budget', 0) < 500:
        errors.append("Minimum investment must be ₹500")
    
    if inputs.get('days', 0) < 1:
        errors.append("Plan duration must be at least 1 day")
    
    if inputs.get('group_size', 0) < 1:
        errors.append("Group size must be at least 1")
    
    return errors


def calculate_budget_breakdown(total_budget, days):
    """Calculate budget breakdown by category"""
    daily_budget = total_budget / days
    
    return {
        'accommodation': round(total_budget * 0.30),  # 30% for accommodation
        'food': round(total_budget * 0.25),           # 25% for food
        'transport': round(total_budget * 0.20),      # 20% for transport
        'activities': round(total_budget * 0.15),     # 15% for activities
        'miscellaneous': round(total_budget * 0.10),  # 10% misc/emergency
        'daily_budget': round(daily_budget)
    }


def get_budget_category(budget):
    """Get professional budget strategy description"""
    if budget <= 1000:
        return "🪙 Essential Economy"
    elif budget <= 5000:
        return "💰 Balanced Value"
    elif budget <= 15000:
        return "💎 Executive Standard"
    else:
        return "👑 Premium Elite"


def calculate_group_split(total_cost, group_size, shared_costs_ratio=0.5):
    """
    Calculate group expense split
    shared_costs_ratio: percentage of costs that are shared (accommodation, transport)
    """
    if group_size <= 1:
        return {
            'total': total_cost,
            'per_person': total_cost,
            'shared_expenses': 0,
            'individual_expenses': total_cost
        }
    
    shared_expenses = total_cost * shared_costs_ratio
    individual_expenses = total_cost - shared_expenses
    
    shared_per_person = shared_expenses / group_size
    individual_per_person = individual_expenses / group_size
    
    return {
        'total': total_cost,
        'per_person': round(shared_per_person + individual_per_person),
        'shared_expenses': round(shared_per_person),
        'individual_expenses': round(individual_per_person)
    }


def get_trip_emoji(trip_type):
    """Get emoji for trip type"""
    emojis = {
        'Solo Adventure': '🧭',
        'Friends Getaway': '👥',
        'Educational Trip': '📚',
        'Family Visit': '👨‍👩‍👧‍👦',
        'Romantic Escape': '💕'
    }
    return emojis.get(trip_type, '✈️')


def truncate_text(text, max_length=100):
    """Truncate text with ellipsis"""
    if len(text) <= max_length:
        return text
    return text[:max_length-3] + "..."


def parse_cost_from_text(text):
    """Extract cost value from text containing ₹ symbol"""
    import re
    matches = re.findall(r'₹\s*([\d,]+)', text)
    if matches:
        # Return the sum of all found costs
        total = sum(int(m.replace(',', '')) for m in matches)
        return total
    return 0
