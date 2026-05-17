from costat.cli import build_parser


def test_build_parser_accepts_analyze_command() -> None:
    parser = build_parser()
    args = parser.parse_args(["analyze", "data.csv", "--mode", "statistician", "--output", "pdf"])

    assert args.command == "analyze"
    assert args.dataset == "data.csv"
    assert args.mode == "statistician"
    assert args.output == "pdf"