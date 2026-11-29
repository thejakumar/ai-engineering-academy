# Academy module 1: AI landscape
# A game studio choosing tools for player support
cases = [([True, False], True), ([False, False], False), ([True, True], True)]
def route(urgent, already_answered):
    return urgent and not already_answered
expected = [True, False, False]
predicted = [route(*x) for x, _ in cases]
assert predicted == expected
print('Rule decisions:', predicted)
print('Observed accuracy:', sum(a == b for a,b in zip(predicted,expected))/len(expected))
