# Deep Learning based Vulnerability Detection:Are We There Yet? 

## Reproducibility

To reproduce the experiment using third-party datasets, please follow the steps:

Note: if you just want to replicate our reproducibility experiment, please skip steps 1-7.

1. Follow the custom to file names `<name>_<VUL>.c`, wehre the `<VUL>` is the Vulnerability identifier of the  function (0 for benign, 1 for vulnerable).
2. Go to code-slicer/joern/. "Run java -cp "./projects/extensions/joern-fuzzyc/build/libs/joern-fuzzyc.jar:./projects/extensions/jpanlib/build/libs/jpanlib.jar:./projects/octopus/lib/*" tools.parser.ParserMain -outformat csv -outdir parsed ../9_projects/" "../9_projects/" can be your dataset.
3. Then it will generate a new folder involving the edges and nodes.
4. Copy your source code folder to "data_preprocessing", rename it as "code". Copy the folder for edges and nodes to "data_preprocessing" too, rename it as "parsed".
5. Run "extract_slices.py", "wv.py", "create_ggnn_data.py" one by one. If there are folders missed, create them manually. Then, it will generate many large ".json.shardx" files
6. Copy the ".json.shardx" files to "Vuld_SySe/representation_learning". Rename them as "mydatax.json"
7. Go to "Vuld_SySe/representation_learning". Modify line 2 of "create_graph_repr.py" to specify your files. Then run it. It will generate respective "*_graph.json" files.
8. Modify line 65 of api_test.py for your "*_graph.json". Then run it to get results.
9. Our results can be found in "results.txt"
