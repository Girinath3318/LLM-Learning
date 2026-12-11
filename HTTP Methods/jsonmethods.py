import json
dict={"a":(1,2),"b":None}
d={1: "x", (1, 2): "y"}
print(json.dumps(d))

import json
data = {"price": 0.1 + 0.2, "tags": {"a", "b"}}
print(json.dumps(data))   ##typeerror