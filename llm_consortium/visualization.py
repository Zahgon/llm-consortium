import json
from typing import List

import numpy as np
import plotly.graph_objects as go
from sklearn.manifold import TSNE

from .db import get_embedding_records_for_run, save_run_visualization


class EmbeddingProjector:


