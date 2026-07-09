from collections import defaultdict

class DisplayBoard:
    def __init__(self, id_):
        self.id = id_
        self.free_count = defaultdict(int)

    def update(self, spots):
        self.free_count.clear()
        for s in spots:
            if s.is_free:
                typ = type(s).__name__
                self.free_count[typ] += 1

    def show_free_slot(self):
        print("\nFree slots by type:")
        print(f"{'Type':<15} {'Count'}")
        for typ, cnt in self.free_count.items():
            print(f"{typ:<15} {cnt}")