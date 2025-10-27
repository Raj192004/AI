from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

# Define the Bayesian Network structure
model = DiscreteBayesianNetwork([
    ('B', 'A'),  # Burglary causes Alarm
    ('E', 'A'),  # Earthquake causes Alarm
    ('A', 'D'),  # Alarm causes David to call
    ('A', 'S')   # Alarm causes Sophia to call
])

# Define the CPDs (Conditional Probability Distributions)
cpd_b = TabularCPD(variable='B', variable_card=2, values=[[0.999], [0.001]])  # Burglary
cpd_e = TabularCPD(variable='E', variable_card=2, values=[[0.998], [0.002]])  # Earthquake

cpd_a = TabularCPD(
    variable='A', variable_card=2,
    values=[[0.999, 0.71, 0.06, 0.05],
            [0.001, 0.29, 0.94, 0.95]],
    evidence=['B', 'E'], evidence_card=[2, 2]
)  # Alarm depends on Burglary and Earthquake

cpd_d = TabularCPD(
    variable='D', variable_card=2,
    values=[[0.99, 0.3],
            [0.01, 0.7]],
    evidence=['A'], evidence_card=[2]
)  # David calls if Alarm rings

cpd_s = TabularCPD(
    variable='S', variable_card=2,
    values=[[0.95, 0.4],
            [0.05, 0.6]],
    evidence=['A'], evidence_card=[2]
)  # Sophia calls if Alarm rings

# Add CPDs to the model
model.add_cpds(cpd_b, cpd_e, cpd_a, cpd_d, cpd_s)

# Check model consistency
assert model.check_model()

# Perform inference
inference = VariableElimination(model)

# Query: Probability of Alarm given Burglary=0, Earthquake=0, David=1, Sophia=1
result = inference.query(variables=['A'], evidence={'B': 0, 'E': 0, 'D': 1, 'S': 1})

# Print the result
print(result)