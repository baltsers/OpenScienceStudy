import json
files = ['mydata1.json','mydata2.json','mydata3.json','mydata4.json','mydata5.json','mydata6.json','mydata7.json','mydata8.json','mydata9.json','mydata10.json']
import numpy as np
import os
import pdb
if not os.path.exists('graph_features'):
    os.mkdir('graph_features')

for file in files:
    new_data = []
    data = json.load(open(file))
    for d in data:
        #pdb.set_trace()
        node_features = np.array(d['full_graph']['node_features'])
        graph_features = np.sum(node_features, axis=0).tolist()
        target = int(d['full_graph']['targets'][0][0])
        new_data.append({
            'graph_feature': graph_features,
            'target': target
        })
    fp = open(file+"_graph.json", 'w')
    json.dump(new_data, fp)
    fp.close()
    print(file)
