# SPDX-License-Identifier: Apache-2.0
# SPDX-FileCopyrightText: Copyright contributors to the vLLM project

from vllm.config.cache import (BlockSize, CacheConfig, CacheDType, MambaDType,
                               PrefixCachingHashAlgo)
from vllm.config.compilation import (CompilationConfig, CompilationLevel,
                                     CUDAGraphMode, PassConfig)
from vllm.config.device import Device, DeviceConfig
from vllm.config.kv_events import KVEventsConfig
from vllm.config.kv_transfer import KVTransferConfig
from vllm.config.load import LoadConfig
from vllm.config.lora import LoRAConfig
from vllm.config.model import (ConvertOption, HfOverrides, LogprobsMode,
                               ModelConfig, ModelDType, ModelImpl,
                               RunnerOption, TaskOption, TokenizerMode,
                               iter_architecture_defaults,
                               try_match_architecture_defaults)
from vllm.logger import init_logger

logger = init_logger(__name__)
logger.info("Starting vllm.config.multimodal in vllm.config")
from vllm.config.multimodal import (MMCacheType, MMEncoderTPMode,
                                    MultiModalConfig)

logger.info("Starting vllm.config.observability in vllm.config")
from vllm.config.observability import DetailedTraceModules, ObservabilityConfig

logger.info("Starting vllm.config.parallel in vllm.config")
from vllm.config.parallel import (DistributedExecutorBackend, EPLBConfig,
                                  ParallelConfig)

logger.info("Starting vllm.config.pooler in vllm.config")
from vllm.config.pooler import PoolerConfig

logger.info("Starting vllm.config.scheduler in vllm.config")
from vllm.config.scheduler import RunnerType, SchedulerConfig, SchedulerPolicy

logger.info("Starting vllm.config.speculative in vllm.config"
            )  # TODO: this is pretty slow with ~50ms
from vllm.config.speculative import SpeculativeConfig
from vllm.config.speech_to_text import SpeechToTextConfig
from vllm.config.structured_outputs import StructuredOutputsConfig

logger.info("Starting vllm.config.utils in vllm.config")
from vllm.config.utils import (ConfigType, SupportsMetricsInfo, config,
                               get_attr_docs, is_init_field, update_config)

logger.info("Starting vllm.config.vllm in vllm.config")
from vllm.config.vllm import (VllmConfig, get_cached_compilation_config,
                              get_current_vllm_config,
                              get_layers_from_vllm_config,
                              set_current_vllm_config)

logger.info("Finished vllm.config.vllm in vllm.config")

__all__ = [
    # From vllm.config.cache
    "BlockSize",
    "CacheConfig",
    "CacheDType",
    "MambaDType",
    "PrefixCachingHashAlgo",
    # From vllm.config.compilation
    "CompilationConfig",
    "CompilationLevel",
    "CUDAGraphMode",
    "PassConfig",
    # From vllm.config.device
    "Device",
    "DeviceConfig",
    # From vllm.config.kv_events
    "KVEventsConfig",
    # From vllm.config.kv_transfer
    "KVTransferConfig",
    # From vllm.config.load
    "LoadConfig",
    # From vllm.config.lora
    "LoRAConfig",
    # From vllm.config.model
    "ConvertOption",
    "HfOverrides",
    "LogprobsMode",
    "ModelConfig",
    "ModelDType",
    "ModelImpl",
    "RunnerOption",
    "TaskOption",
    "TokenizerMode",
    "iter_architecture_defaults",
    "try_match_architecture_defaults",
    # From vllm.config.multimodal
    "MMCacheType",
    "MMEncoderTPMode",
    "MultiModalConfig",
    # From vllm.config.observability
    "DetailedTraceModules",
    "ObservabilityConfig",
    # From vllm.config.parallel
    "DistributedExecutorBackend",
    "EPLBConfig",
    "ParallelConfig",
    # From vllm.config.pooler
    "PoolerConfig",
    # From vllm.config.scheduler
    "RunnerType",
    "SchedulerConfig",
    "SchedulerPolicy",
    # From vllm.config.speculative
    "SpeculativeConfig",
    # From vllm.config.speech_to_text
    "SpeechToTextConfig",
    # From vllm.config.structured_outputs
    "StructuredOutputsConfig",
    # From vllm.config.utils
    "ConfigType",
    "SupportsMetricsInfo",
    "config",
    "get_attr_docs",
    "is_init_field",
    "update_config",
    # From vllm.config.vllm
    "VllmConfig",
    "get_cached_compilation_config",
    "get_current_vllm_config",
    "set_current_vllm_config",
    "get_layers_from_vllm_config",
]
