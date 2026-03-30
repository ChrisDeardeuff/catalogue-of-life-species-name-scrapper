import csv
import sys
import re
import numpy as np
import matplotlib.pyplot as plt
from collections import Counter



# Press the green button in the gutter to run the script.
if __name__ == '__main__':
        #some fields are very large in the file
        csv.field_size_limit(sys.maxsize)
        #Open taxon.tsv and read it with the tab delimiter.
        species_file = open('taxon.tsv')
        species_reader = csv.reader(species_file, delimiter='\t')

        #variables for counting, regex pattern match, and lists for storage.
        i = 0
        mammals = 0
        aves = 0
        pattern = re.compile("([0-9][0-9][0-9][0-9])")

        mammalNamesByYear = []
        avesNamesByYear = []

        #Proceed through each field in the file, if it is an accepted species in mammalia, or aves, sort it by decade
        #into the corresponding list. Error handling if any errors are encountered with an entry (There are some rows which
        # do not correspond to a species and are formatted weird and will throw an error for range 22, this handles those cases).
        for row in species_reader:
            i = i + 1
            try:
                if 'Mammalia' in row[22] and 'accepted' in row[6] and row[7] == 'species' :
                    mammals = mammals + 1

                    year = pattern.findall(row[8])[0]
                    decade = int(year) - int(year[-1:])

                    if decade < 1800:
                        decade = 1700

                    mammalNamesByYear.append(str(decade) + 's')

                if 'Aves' in row[22] and 'accepted' in row[6] and row[7] == 'species' :
                    aves = aves + 1
                    year = pattern.findall(row[8])[0]
                    decade = int(year) - int(year[-1:])
                    if decade < 1800:
                        decade = 1700

                    avesNamesByYear.append(str(decade) + 's')
            except IndexError:
                print('Row: ' + str(i) + ' has an index error trying to get class')

        #sort the lists ascending for better display on the graph
        mammalNamesByYear.sort()
        avesNamesByYear.sort()

        #set up the graphs for mammals
        labels, values = zip(*Counter(mammalNamesByYear).items())

        indexes = np.arange(len(labels))
        width = 0.5
        plt.figure(1)
        plt.title('World mammals named per year')
        plt.bar(indexes, values, width)
        plt.yticks(np.arange(min(values)-52, max(values) + 50, 50))
        plt.xticks(indexes, labels)

        #set up the graphs for birds
        avesLabels, avesValues = zip(*Counter(avesNamesByYear).items())

        avesIndexes = np.arange(len(avesLabels))

        plt.figure(2)
        plt.title('World birds named per year')

        plt.bar(avesIndexes, avesValues, width)
        plt.yticks(np.arange(min(avesValues) - 58, max(avesValues) + 200, 200))
        plt.xticks(avesIndexes, avesLabels)

        #show both plots
        plt.show()