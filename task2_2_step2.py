from mrjob.job import MRJob

TOP_GENRES = ['Action', 'Sports', 'Shooter']   # replace with your actual top 3 genres

class MRDecadeGenreSales(MRJob):

    def mapper(self, _, line):
        fields = line.strip().split('\t')

        try:
            genre = fields[0].strip()
            platform = fields[1].strip()
            publisher = fields[2].strip()
            global_sales = float(fields[3].strip())
            year = int(float(fields[4].strip()))

            if genre.lower() in [g.lower() for g in TOP_GENRES]:
                decade = (year // 10) * 10
                decade_label = f"{decade}-{decade+9}"
                yield f"{genre}\t{decade_label}", global_sales

        except (ValueError, IndexError):
            pass

    def reducer(self, key, values):
        yield key, sum(values)

if __name__ == '__main__':
    MRDecadeGenreSales.run()