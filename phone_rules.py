"""Which node values send a phone or Alexa alert."""
TITLE = 'Stocks'
QUIET = ('price',)
# (nodedef, driver, label, bad values or 'count' or 'new' or 'change', words, good values)
RULES = [
    ('controller', 'ST', 'connection', {0}, {0: 'to the price source lost', 1: 'restored'}, (1,)),
    ('stock', 'GV17', 'price', {1, 2}, {1: 'is up past your alert level', 2: 'is down past your alert level'}, (0,)),
]
