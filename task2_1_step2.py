from mrjob.job import MRJob


TOP_PLATFORMS = ['PS2', 'X360', 'PS3']

class MRYearlyPlatformSales(MRJob):
    def mapper(self, _, line):
        fields = line.split('\t')
        try:
            platform = fields[1]
            global_sales = float(fields[3])
            year = fields[4]
            if platform in TOP_PLATFORMS:
                yield (platform, year), global_sales
        except (ValueError, IndexError):
            pass

    def reducer(self, key, sales):
        yield key, sum(sales)

if __name__ == '__main__':
    MRYearlyPlatformSales.run()