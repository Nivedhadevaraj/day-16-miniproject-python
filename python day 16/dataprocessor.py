class BatchDataIterator:
    def __init__(self, filename, batch_size=3):
        self.file = open(filename, "r")   
        self.batch_size = batch_size

    def __iter__(self):
        return self

    def __next__(self):
        batch = []
        for _ in range(self.batch_size):
            line = self.file.readline()

            if not line:   
                break

            batch.append(line.strip())
     
        if not batch:
            self.file.close()
            raise StopIteration

        return batch
with open("students.txt", "w") as f:
    f.write("Asha\nBala\nCharan\nDinesh\nEswar\nFarook\nGita\nHari\n")
reader = BatchDataIterator("students.txt", batch_size=3)

for batch in reader:
    print("Batch:", batch)