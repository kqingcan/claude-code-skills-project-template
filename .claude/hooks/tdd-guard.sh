#!/bin/bash
# TDD Guard Hook - 确保遵循测试驱动开发原则
# 在文件写入前检查是否存在对应的测试文件

set -e

FILE_PATH="$1"
ACTION="$2"

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# 检查是否为源代码文件
is_source_file() {
    case "$1" in
        *.ts|*.tsx|*.js|*.jsx|*.py|*.go|*.rs)
            return 0
            ;;
        *)
            return 1
            ;;
    esac
}

# 获取对应的测试文件路径
get_test_file() {
    local file="$1"
    local dir=$(dirname "$file")
    local base=$(basename "$file")
    local name="${base%.*}"
    local ext="${base##*.}"

    # 常见测试文件命名模式
    echo "$dir/${name}.test.${ext}"
    echo "$dir/${name}.spec.${ext}"
    echo "$dir/__tests__/${name}.test.${ext}"
}

# 检查测试文件是否存在
check_test_exists() {
    local file="$1"

    for test_file in $(get_test_file "$file"); do
        if [[ -f "$test_file" ]]; then
            return 0
        fi
    done
    return 1
}

# 主逻辑
main() {
    #跳过测试文件本身
    if [[ "$FILE_PATH" =~ \.(test|spec)\. ]]; then
        exit 0
    fi

    # 跳过非源代码文件
    if ! is_source_file "$FILE_PATH"; then
        exit 0
    fi

    # 检查测试文件
    if ! check_test_exists "$FILE_PATH"; then
        echo -e "${YELLOW}⚠️  TDD Warning${NC}"
        echo -e "No test file found for: ${FILE_PATH}"
        echo -e "Consider writing tests first (Red-Green-Refactor)"
        # 警告但不阻止 (设为 exit 1可阻止)
        exit 0
    fi

    echo -e "${GREEN}✅ TDD Check passed${NC}"
}

main "$@"
