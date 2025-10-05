# SPDX-License-Identifier: Apache-2.0
# SPDX-FileCopyrightText: Copyright contributors to the vLLM project
from typing import TYPE_CHECKING

from vllm import envs
from vllm.utils import LazyLoader

if envs.VLLM_USE_MODELSCOPE:
    try:
        # Patch here, before each import happens
        import modelscope
        from packaging import version

        # patch_hub begins from modelscope>=1.18.1
        if version.parse(modelscope.__version__) <= version.parse('1.18.0'):
            raise ImportError(
                'Using vLLM with ModelScope needs modelscope>=1.18.1, please '
                'install by `pip install modelscope -U`')
        from modelscope.utils.hf_util import patch_hub

        # Patch hub to download models from modelscope to speed up.
        patch_hub()
    except ImportError as err:
        raise ImportError(
            "Please install modelscope>=1.18.1 via "
            "`pip install modelscope>=1.18.1` to use ModelScope.") from err

if TYPE_CHECKING:
    import transformers
    from transformers import (AutoTokenizer, MistralTokenizer,
                              PreTrainedTokenizer, PreTrainedTokenizerFast,
                              ProcessorMixin)
else:
    AutoTokenizer = LazyLoader("AutoTokenizer", globals(), "transformers")
    AutoTokenizer = LazyLoader("AutoTokenizer", globals(), "transformers")
    MistralTokenizer = LazyLoader("MistralTokenizer", globals(),
                                  "transformers")
    PreTrainedTokenizer = LazyLoader("PreTrainedTokenizer", globals(),
                                     "transformers")
    PreTrainedTokenizerFast = LazyLoader("PreTrainedTokenizerFast", globals(),
                                         "transformers")
    ProcessorMixin = LazyLoader("ProcessorMixin", globals(), "transformers")
    transformers = LazyLoader("transformers", globals(), "transformers")
