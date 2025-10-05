# SPDX-License-Identifier: Apache-2.0
# SPDX-FileCopyrightText: Copyright contributors to the vLLM project
import logging

logging.basicConfig(format='%(asctime)s %(levelname)-8s %(message)s',
                    level=logging.DEBUG,
                    datefmt='%Y-%m-%d %H:%M:%S')
logger = logging.getLogger(__name__)
logger.info("Starting from cli")

# from vllm.entrypoints.cli.benchmark.latency import BenchmarkLatencySubcommand
# from vllm.entrypoints.cli.benchmark.serve import BenchmarkServingSubcommand
# from vllm.entrypoints.cli.benchmark.throughput import (
#     BenchmarkThroughputSubcommand)
#
# logger.info(f"FInished cli import")
#
# __all__: list[str] = [
#     "BenchmarkLatencySubcommand",
#     "BenchmarkServingSubcommand",
#     "BenchmarkThroughputSubcommand",
# ]
