# SPDX-License-Identifier: Apache-2.0
# SPDX-FileCopyrightText: Copyright contributors to the vLLM project
'''The CLI entrypoints of vLLM

Note that all future modules must be lazily loaded within main
to avoid certain eager import breakage.'''
from __future__ import annotations

import logging

logger = logging.getLogger(__name__)
logger.info("Starting from main")

import importlib.metadata


def main():
    logger.info("Starting from main:main")

    import vllm.entrypoints.cli.benchmark.main
    logger.info("Starting vllm.entrypoints.cli.collect_env from main:main")
    import vllm.entrypoints.cli.collect_env
    logger.info("Starting vllm.entrypoints.cli.openai from main:main")
    import vllm.entrypoints.cli.openai
    logger.info("Starting vllm.entrypoints.cli.run_batch from main:main")
    import vllm.entrypoints.cli.run_batch
    logger.info("Starting vllm.entrypoints.cli.serve from main:main")
    import vllm.entrypoints.cli.serve
    logger.info("Starting vllm.entrypoints.utils from main:main")
    from vllm.entrypoints.utils import VLLM_SUBCMD_PARSER_EPILOG, cli_env_setup
    from vllm.utils import FlexibleArgumentParser

    CMD_MODULES = [
        vllm.entrypoints.cli.openai,
        vllm.entrypoints.cli.serve,
        vllm.entrypoints.cli.benchmark.main,
        vllm.entrypoints.cli.collect_env,
        vllm.entrypoints.cli.run_batch,
    ]

    cli_env_setup()

    parser = FlexibleArgumentParser(
        description="vLLM CLI",
        epilog=VLLM_SUBCMD_PARSER_EPILOG.format(subcmd="[subcommand]"),
    )
    parser.add_argument(
        '-v',
        '--version',
        action='version',
        version=importlib.metadata.version('vllm'),
    )
    subparsers = parser.add_subparsers(required=False, dest="subparser")
    cmds = {}

    for cmd_module in CMD_MODULES:
        logger.info(f"Starting cmd_init for {cmd_module}")
        new_cmds = cmd_module.cmd_init()
        for cmd in new_cmds:
            logger.info(f"Starting subparser_init for {cmd}")
            cmd.subparser_init(subparsers).set_defaults(
                dispatch_function=cmd.cmd)
            cmds[cmd.name] = cmd
    logger.debug("Parsing arguments")
    args = parser.parse_args()
    if args.subparser in cmds:
        cmds[args.subparser].validate(args)

    if hasattr(args, "dispatch_function"):
        args.dispatch_function(args)
    else:
        logger.debug("Printing help")
        parser.print_help()


logger.info("Finished from main")

if __name__ == "__main__":
    main()
