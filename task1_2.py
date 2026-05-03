from mrjob.job import MRJob
from mrjob.step import MRStep

class MRTotalGenreSales(MRJob):

    def mapper(self, _, line):

        try:
            fields = line.split('\t')
            genre = fields[0]
            global_sales = float(fields[3])
            yield genre, global_sales
        except (ValueError, IndexError):

            pass

    def reducer(self, genre, sales):

        yield genre, sum(sales)


if __name__ == '__main__':
    MRTotalGenreSales.run()