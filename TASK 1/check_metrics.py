import ragas.metrics as m

print([x for x in dir(m) if "Faith" in x or "Relev" in x or "Precision" in x or "Context" in x])
