# Overview
This script reads a tsv file from Catalogue of Life and parses every mammal and 
avian taxon that has been described and sorts their publication date into decades. 

This script was inspired by the graphs in "The Evolution of Phylogenetic Systematics" by Andrew Hamilton. 
The original graphs can be found in Chapter 1. Reflections on the History of Systematics
by Robert E. Kohler.

a) ![world_bird_species_original.png](assets/world_bird_species_original.png)
b) ![world_mammal_species_original.png](assets/world_mammal_species_original.png)
“First descriptions of bird (a), mammal (b), by decade, showing peaks of collecting and discovery.” (Kohler, 2006).

# Setup
To run this script you will need to download the Catalogue of Life dataset from https://www.gbif.org/dataset/7ddf754f-d193-4cc9-b351-99906754a03b
Once downloaded, unzip and move taxon.tsv into the project root directory.

# Output

The script should generate two graphs which look similar to the ones in the assets folder.

![World birds named per year.png](assets/World%20birds%20named%20per%20year.png)
![World mammals named per year.png](assets/World%20mammals%20named%20per%20year.png)
