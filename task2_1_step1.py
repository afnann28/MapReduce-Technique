from mrjob.job import MRJob

class MRTotalPlatformSales(MRJob):
    def mapper(self, _, line):
        fields = line.split('\t')
        try:
            platform = fields[1]
            global_sales = float(fields[3])
            yield platform, global_sales
        except (ValueError, IndexError):
            pass


    def reducer(self, platform, sales):
        yield platform, sum(sales)

if __name__ == '__main__':
    MRTotalPlatformSales.run()