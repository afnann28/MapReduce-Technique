from mrjob.job import MRJob


TOP_PLATFORMS = ['PS2', 'X360', 'PS3']

class MRPublisherSales(MRJob):
    def mapper(self, _, line):
        fields = line.split('\t')
        try:
            platform = fields[1].strip()
            publisher = fields[2].strip()
            global_sales = float(fields[3].strip())
            
            if platform in TOP_PLATFORMS:
                yield publisher, global_sales
        except (ValueError, IndexError):
            pass

    def reducer(self, publisher, sales):
        yield publisher, sum(sales)

if __name__ == '__main__':
    MRPublisherSales.run()