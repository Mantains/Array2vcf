# Arry2vcf: SNP Array to VCF Converter

`Arry2vcf.py` is a lightweight Python script designed to convert **SNP Array genotype data** (in CSV format) into the standard **VCF (Variant Call Format, v4.2)** used in bioinformatics.

This tool is useful for preparing array-based data for GWAS, imputation, or other downstream analyses that require VCF input.

## ✨ Features

* **Format Conversion**: Converts CSV matrix data to VCF v4.2.
* **Dynamic ALT Detection**: Automatically identifies alternative alleles based on sample genotypes relative to the reference.
* **Genotype Encoding**: Converts character-based genotypes (e.g., `AA`, `AG`) to VCF numeric format (`0/0`, `0/1`, `1/1`).
* **Missing Data Handling**: Automatically converts `NA`, `nan`, or empty fields to standard VCF missing format (`./.`).
* **Indel Filtering**: Skips markers explicitly labeled as insertions (`ins`) or deletions (`del`) to focus on SNPs.

## 🛠️ Dependencies

To run this script, you need **Python 3** and the **pandas** library.

```bash
pip install pandas
```

## 📋Input Format

The input file must be a **Comma-Separated Values (CSV)* file.

### Required Columns

The file header must contain the following case-sensitive columns:

- ID: The SNP identifier (e.g., rsID).

- chrom: Chromosome number.

- position: Physical position (bp).

- ref: The Reference Allele.

### Sample Columns

Columns starting from the 5th column are treated as samples. The header name is the Sample ID. Cell values should be genotype strings (e.g., AA, AT, TT).

**Example Input** (example_input.csv)
```Code snippet
ID,chrom,position,ref,SAMPLE1,SAMPLE2,SAMPLE3
rs001,1,10500,A,AA,AG,GG
rs002,1,10501,G,GG,NA,GT
rs003,2,20100,T,TT,TC,CC
```
## 🚀 Usage
Run the script from the command line:

```Bash

# Syntax
python3 Arry2vcf.py <input_csv> <output_vcf>

# Example
python3 Arry2vcf.py raw_data.csv output.vcf
```

## ⚠️ Limitations
1. **Separator**: The script strictly expects **Comma (,)** separators.

2. **Ploidy**: The script expects diploid data (genotype strings of length 2). Genotypes with lengths > 2 will trigger a warning.

3. **Indels**: Rows or genotypes containing strings "ins" or "del" are treated as missing or skipped to prevent errors in SNP calling.
