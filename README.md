# Long-Read Quality Control Pipeline

## Prerequisites
You need to ensure you have Docker and Java installed on your machine. If you do not have them installed (assuming you are using Mac or Windows) you can simply install Docker Desktop and run following command:

```winget install EclipseAdoptium.Temurin.17.JDK```  -> for Windows

```brew install --cask temurin``` -> for Mac

Just in case if you use WSL or any Debian based distribution:

```sudo apt update```\
```sudo apt install default-jre```

After you are done with these steps, run the following command:

```curl -s https://get.nextflow.io | bash```

## Running the workflow
If you have any other .fastq files, make sure to put it under the data folder.

### Step 1:
Since we are done with the installation steps, run the following command to build the image:

```docker build -t longread-pipeline:latest .```

### Step 2:
Run the pipeline with the following command:

```./nextflow run main.nf -with-docker longread-pipeline:latest```

This step will process the reads in the data/ folder, run NanoPlot, and generate the CSV statistics

### Step 3:
Run the visualization script:

```docker run --rm -v $(pwd):/workspace -w /workspace longread-pipeline:latest python visualize_stats.py results/Read_Stats/barcode77_stats.csv```

This command will generate the distribution plots and view the summary statistics. If you used any other .fastq files change the CSV file name with yours



## Email

Subject: Quality check results for the new long-read data

Dear Professor Kılıç,

I just finished running the initial quality checks on the raw long-read sequencing data you sent over. Since we wanted to be sure about the run's quality before going on with the full alignment, I put together a quick automated script to scan the reads and generate some visual distributions for us.

Overall, the data looks really healthy. First, the read lengths are exactly what we'd hope for from a long-read run. We got a solid distribution without too many fragmented, short reads, which tells me the DNA prep was quite successful (the median length is around [X] bases).

The quality scores are also very strong. Most of the reads are more than our usual accuracy thresholds, so we can definitely trust the base calls from the machine. Finally, the GC content shows a normal, expected curve, meaning there are no obvious signs of contamination or sequencing bias.

Given that both the lengths and the read qualities are in great shape, I definitely recommend we go ahead with the alignment step against the reference genome.

I’ve attached the distribution graphs to this email so you can take a look at the overall spread yourself. I've also backed up all the code I used for this on my GitHub.

Let me know if you'd like me to start the alignment process!

Best regards,
Emel Tekin