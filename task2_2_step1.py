from mrjob.job import MRJob

class MRTotalGenreSales(MRJob):
    def mapper(self, _, line):
        fields = line.split('\t')
        try:
            genre = fields[0]
            global_sales = float(fields[3])
            yield genre, global_sales
        except (ValueError, IndexError):
            pass

    def reducer(self, genre, sales):
        yield genre, sum(sales)

if __name__ == '__main__':
    MRTotalGenreSales.run()