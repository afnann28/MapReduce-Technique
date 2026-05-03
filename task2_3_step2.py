from mrjob.job import MRJob

TOP_PUBLISHERS = ['Electronic Arts', 'Sony Computer Entertainment', 'Take-Two Interactive']

class MRDecadePublisherSales(MRJob):
    def mapper(self, _, line):
        fields = line.split('\t')
        try:
            publisher = fields[2].strip()
            year = int(float(fields[4].strip()))
            global_sales = float(fields[3].strip())

            if publisher in TOP_PUBLISHERS:
                decade = (year // 10) * 10
                yield f"{publisher}\t{decade}s", global_sales
        except (ValueError, IndexError):
            pass

    def reducer(self, key, sales):
        yield key, sum(sales)

if __name__ == '__main__':
    MRDecadePublisherSales.run()