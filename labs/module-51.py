# Academy module 51: Advanced learning
# A game experimenting with reward-driven policies
rewards=[1,0,1];gamma=.9
value=sum(gamma**i*r for i,r in enumerate(rewards))
assert abs(value-1.81)<1e-9
logged_actions={'left','right'};candidate_action='jump'
print('Discounted return:',value,'Candidate covered:',candidate_action in logged_actions)
assert candidate_action not in logged_actions
print('A value estimate for the unseen action lacks direct logged support.')
