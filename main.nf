nextflow.enable.dsl=2

params.reads = "$baseDir/data/*.fastq"
params.outdir = "$baseDir/results"

process NANOPLOT_QC {
    publishDir "${params.outdir}/QC_NanoPlot", mode: 'copy'
    container 'longread-pipeline:latest'

    input:
    path reads

    output:
    path "nanoplot_out/*"

    script:
    """
    NanoPlot -t 2 --fastq ${reads} -o nanoplot_out
    """
}

process PYTHON_READ_STATS {
    publishDir "${params.outdir}/Read_Stats", mode: 'copy'
    container 'longread-pipeline:latest'

    input:
    path reads

    output:
    path "${reads.baseName}_stats.csv"

    script:
    """
    #!/usr/bin/env python3
    import csv
    from Bio import SeqIO
    from Bio.SeqUtils import gc_fraction

    input_fastq = "${reads}"
    output_csv = "${reads.baseName}_stats.csv"

    with open(output_csv, mode='w', newline='') as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(['Read_ID', 'Length', 'GC_Content_Pct', 'Mean_Quality'])

        for record in SeqIO.parse(input_fastq, "fastq"):
            read_id = record.id
            length = len(record)

            if length > 0:
                gc_content = gc_fraction(record.seq) * 100

                phred_scores = record.letter_annotations["phred_quality"]
                mean_quality = sum(phred_scores) / length
            else:
                gc_content = 0.0
                mean_quality = 0.0

            writer.writerow([read_id, length, round(gc_content, 2), round(mean_quality, 2)])
    """
}

workflow {
    reads_ch = Channel.fromPath(params.reads, checkIfExists: true)

    NANOPLOT_QC(reads_ch)
    PYTHON_READ_STATS(reads_ch)
}