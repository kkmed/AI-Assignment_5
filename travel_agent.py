import sys
from rdflib import Graph, URIRef

def load_kb():
    g = Graph()
    g.parse("kb.ttl", format="turtle")
    return g

def query_attractions(g, preference_uri):
    query = """
    PREFIX ex: <http://example.org/travel#>
    SELECT ?name ?cost ?rating WHERE {
        ?attraction a ex:Destination .
        ?attraction ex:hasCategory ?pref .
        ?attraction ex:hasName ?name .
        ?attraction ex:hasCost ?cost .
        ?attraction ex:hasRating ?rating .
    }
    """
    results = g.query(query, initBindings={'pref': URIRef(preference_uri)})
    return [(str(row.name), int(row.cost), float(row.rating)) for row in results]

def query_food_pairings(g, preference_uri):
    query = """
    PREFIX ex: <http://example.org/travel#>
    SELECT ?name ?cost WHERE {
        ?food a ex:DiningOption .
        ?food ex:pairsWithInterest ?pref .
        ?food ex:hasName ?name .
        ?food ex:hasCost ?cost .
    }
    """
    results = g.query(query, initBindings={'pref': URIRef(preference_uri)})
    return [(str(row.name), int(row.cost)) for row in results]

def main():
    g = load_kb()
    print("Welcome to the Semantic Travel Planner Prototype!")
    print("Select your travel interest:")
    print("1. Wine Tasting")
    print("2. Nature & Outdoors")
    print("3. History & Museums")
    
    choice = input("Enter choice (1-3): ").strip()
    mapping = {
        "1": "http://example.org/travel#WineLover",
        "2": "http://example.org/travel#Nature",
        "3": "http://example.org/travel#History"
    }
    
    if choice not in mapping:
        print("Invalid choice.")
        return
        
    try:
        budget = float(input("Enter your maximum budget ($): ").strip())
    except ValueError:
        print("Invalid budget amount.")
        return
        
    pref_uri = mapping[choice]
    attractions = query_attractions(g, pref_uri)
    foods = query_food_pairings(g, pref_uri)
    
    valid_plans = []
    for att_name, att_cost, rating in attractions:
        for food_name, food_cost in foods:
            total_cost = att_cost + food_cost
            if total_cost <= budget:
                valid_plans.append({
                    'attraction': att_name,
                    'attraction_cost': att_cost,
                    'rating': rating,
                    'food': food_name,
                    'food_cost': food_cost,
                    'total_cost': total_cost
                })
                
    valid_plans.sort(key=lambda x: x['rating'], reverse=True)
    
    print("\n=============================================")
    print("    PERSONALISED TOUR PLAN & COST ASSESSMENT ")
    print("=============================================")
    
    if not valid_plans:
        print("\nSorry! No travel packages match your budget.")
        print("Consider increasing your budget or choosing a different category.")
        return
        
    print(f"\nFound {len(valid_plans)} suitable plan(s) within your ${budget:.2f} budget:\n")
    for i, plan in enumerate(valid_plans, 1):
        print(f"Option #{i} (Score/Rating: {plan['rating']}):")
        print(f"  - Morning: Visit {plan['attraction']} (Entry: ${plan['attraction_cost']})")
        print(f"  - Afternoon: Dine at {plan['food']} (Avg: ${plan['food_cost']})")
        print(f"  - Cost Assessment:")
        print(f"    * Total Package Cost: ${plan['total_cost']:.2f}")
        print(f"    * Remaining Surplus: ${budget - plan['total_cost']:.2f}")
        print("-" * 45)

if __name__ == '__main__':
    main()
