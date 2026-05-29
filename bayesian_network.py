import sys
from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

def main():
    model = DiscreteBayesianNetwork([
        ('Difficulty', 'Grade'),
        ('Intelligence', 'Grade'),
        ('Intelligence', 'SAT'),
        ('Grade', 'Letter')
    ])

    cpd_difficulty = TabularCPD(
        variable='Difficulty', 
        variable_card=2, 
        values=[[0.6], [0.4]]
    )

    cpd_intelligence = TabularCPD(
        variable='Intelligence', 
        variable_card=2, 
        values=[[0.7], [0.3]]
    )

    cpd_grade = TabularCPD(
        variable='Grade', 
        variable_card=3,
        values=[
            [0.3, 0.9, 0.05, 0.5],
            [0.4, 0.08, 0.25, 0.3],
            [0.3, 0.02, 0.7, 0.2]
        ],
        evidence=['Difficulty', 'Intelligence'],
        evidence_card=[2, 2]
    )

    cpd_sat = TabularCPD(
        variable='SAT', 
        variable_card=2,
        values=[
            [0.95, 0.2],
            [0.05, 0.8]
        ],
        evidence=['Intelligence'],
        evidence_card=[2]
    )

    cpd_letter = TabularCPD(
        variable='Letter', 
        variable_card=2,
        values=[
            [0.1, 0.4, 0.99],
            [0.9, 0.6, 0.01]
        ],
        evidence=['Grade'],
        evidence_card=[3]
    )

    model.add_cpds(cpd_difficulty, cpd_intelligence, cpd_grade, cpd_sat, cpd_letter)
    model.check_model()

    print("====================================================")
    print("    STUDENT BAYESIAN NETWORK SUCCESSFULLY CREATED    ")
    print("====================================================\n")
    print(f"Nodes in Network: {model.nodes()}")
    print(f"Edges in Network: {model.edges()}\n")

    inference = VariableElimination(model)

    print("----------------------------------------------------")
    print(" 1. CAUSAL REASONING (Prediction)")
    print(" Query: P(Letter | Intelligence = High)")
    print(" Description: Probability of a good recommendation letter")
    print("              given the student has high intelligence.")
    print("----------------------------------------------------")
    res1 = inference.query(variables=['Letter'], evidence={'Intelligence': 1})
    print(res1)

    print("----------------------------------------------------")
    print(" 2. DIAGNOSTIC REASONING (Abduction)")
    print(" Query: P(Difficulty | Grade = C)")
    print(" Description: Probability of the course being hard")
    print("              given the student got a 'C' grade.")
    print("----------------------------------------------------")
    res2 = inference.query(variables=['Difficulty'], evidence={'Grade': 2})
    print(res2)

    print("----------------------------------------------------")
    print(" 3. INTERCAUSAL REASONING (Explaining Away)")
    print(" Query A: P(Intelligence | Grade = C)")
    print(" Description: Probability of student intelligence given a 'C' grade.")
    print("----------------------------------------------------")
    res3a = inference.query(variables=['Intelligence'], evidence={'Grade': 2})
    print(res3a)

    print("----------------------------------------------------")
    print(" Query B: P(Intelligence | Grade = C, Difficulty = Hard)")
    print(" Description: Probability of student intelligence given a 'C' grade")
    print("              AND knowing the course exam was extremely hard.")
    print("----------------------------------------------------")
    res3b = inference.query(variables=['Intelligence'], evidence={'Grade': 2, 'Difficulty': 1})
    print(res3b)

if __name__ == '__main__':
    main()
