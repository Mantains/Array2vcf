# This script converts a csv formatted genotype data file from SNP array to a standard vcf file.
# The csv file should have the following columns:
# ID, chrom, position, ref, SAMPLE1, SAMPLE2, ...
# An example input is provided in 'example_input.csv'.

import sys
import pandas as pd
import argparse
import datetime

def main():
    parser = argparse.ArgumentParser(description='Convert tsv to vcf')
    parser.add_argument('input', help='input tsv file', nargs='?')
    parser.add_argument('output', help='output vcf file', nargs='?')
    args = parser.parse_args()

    ## define and deal with help message
    help_message = '''
    This script converts a csv formatted genotype data file from SNP array to a standard vcf file.
    The csv file should have the following columns:
    ID, chrom, position, ref, SAMPLE1, SAMPLE2, ...
    An example input is provided in 'github.com/Mantains/Array2vcf/example_input.csv'.

    Usage:
    python3 Array2vcf.py input.csv output.vcf

    Author: Mantains
    Date: 2025-11-24
    '''

    if not args.input or not args.output:
        print(help_message)
        sys.exit(1)
    ## read input file and check format
    ### The input file is expected to be a csv file with ',' as separator
    df = pd.read_csv(args.input, sep=',', na_values=['NA', 'nan', 'NAN', 'NaN', ''])

    ### check required columns
    required_cols = ['ID', 'chrom', 'position', 'ref']
    for col in required_cols:
        if col not in df.columns:
            print('Error: input file must contain column "{}"!'.format(col))
            sys.exit(1)
    ### check at least one sample column
    if df.shape[1] <= 4:
        print('Error: input file must contain at least one sample column!')
        sys.exit(1)
    with open(args.output, 'w') as f:
        ## write header
        f.write('##fileformat=VCFv4.2\n') # file format
        f.write('##fileDate={}\n'.format(datetime.datetime.now().strftime('%Y%m%d')))
        f.write('##FORMAT=<ID=GT,Number=1,Type=String,Description="Genotype">\n')
        f.write('#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\tFORMAT\t{}\n'.format('\t'.join(df.columns[4:])))
        for i, row in df.iterrows():
            ## get elements
            chrom = row['chrom']
            position = row['position']
            ref = row['ref']
            alts = set()
            gt = []
            ## deal with alt
            for g_sample in row[4:]:
                ## skip missing data and indels
                if pd.isnull(g_sample) or 'ins' in str(g_sample) or 'del' in str(g_sample):
                    continue
                if len(str(g_sample)) > 2:
                    print('Warning: multiple alleles in sample {} at {}:{}!'.format(row['ID'], chrom, position))
                    continue
                alts.update(list(g_sample))
            # remove ref from alts
            if ref in alts:
                alts.remove(ref)
            alt = ','.join(alts)
            if alt == '':
                alt = '.'
            ## deal with gt
            for g in row[4:]:
                gt_sample = []
                #print(g)
                #print(pd.isnull(g))
                ## skip missing data and indels
                if pd.isnull(g) or 'ins' in str(g) or 'del' in str(g):
                    gt.append('./.')
                else:
                    for hap in list(str(g)):
                        if hap == ref:
                            gt_sample.append('0')
                        else:
                            gt_sample.append(str(1 + list(alts).index(hap)))
                    gt.append('/'.join(gt_sample))

            f.write('{}\t{}\t{}\t{}\t{}\t.\t.\t.\tGT\t{}\n'.format(chrom, position, row['ID'], ref, alt, '\t'.join(gt)))
    print('Done!')
if __name__ == '__main__':
    main()
 