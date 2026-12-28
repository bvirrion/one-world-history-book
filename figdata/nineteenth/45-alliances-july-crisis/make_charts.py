"""Chapter 45 of Book 6: armies of 1914 in peace and after mobilisation."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    a = load_cited(__file__, "armies")
    a["pos"] = range(1, len(a) + 1)
    write_table(a[["pos", "peace", "mobilised"]], __file__, "armies")
