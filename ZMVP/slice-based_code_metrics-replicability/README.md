# ZM_Source_Code_Metrics (debug version)
ZM Src Code Metrics allows you to calculate several code metrics: LOC, McCab and Halstead. This tool is developed in C ++ (tested on Windows and Linux) and whose aim is to support several programming languages. It generates a global report (project metrics) and detailed by file in the form of an XML file.

This version works very well, but some optimizations and functionalities must be added.

## Go to ZM_Source_Code_Metrics to convert third-party dataset to the .arff file for the model to train and test.

To reproduce the experiment, please follow the steps:

1. In your dataset, ensure that all the source code files are not in a subdirectory. Make sure that the file names of vulnerable files have “cve” or “CVE” substring

2. Enter a linux environment. Run “./zm_source_code_metrics /path/to/your/dataset/ cpp > metrics.txt“ to get the output to metrics.txt

3. Run “python ./convert.py” to get “dataset.arff” and rename it to "replicability.arff"

4. Go to partial or full directory, run the tool on your "replicability.arff". The executable file in partial directory has been recompiled and you just need to choose PU_dataset.diff as the training dataset and it will automatically use replicability.arff to test.