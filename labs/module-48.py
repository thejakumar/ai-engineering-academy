# Academy module 48: AI product design
# A small business deciding whether an AI feature is worth building
tasks=1000;inference_cost=.03;review_fraction=.1;review_minutes=2;hourly_value=30
gross_minutes_saved=tasks*4
review_cost=tasks*review_fraction*review_minutes/60*hourly_value
total_cost=tasks*inference_cost+review_cost
gross_value=gross_minutes_saved/60*hourly_value
assert tasks*inference_cost==30
print('Hypothetical gross value:',gross_value,'Review+inference cost:',total_cost,'Net before other overhead:',gross_value-total_cost)
