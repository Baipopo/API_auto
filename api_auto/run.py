#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
测试运行入口
"""

import os
import sys
import pytest
import argparse
from datetime import datetime
from config.config import Config

def run_tests(test_path=None, env="test", report_type="html", parallel=1):
    """
    运行测试
    :param test_path: 测试用例路径
    :param env: 测试环境
    :param report_type: 报告类型 (html/allure)
    :param parallel: 并行数量
    """
    # 设置测试路径
    if test_path is None:
        test_path = os.path.join(Config.BASE_DIR, "testcases")
    
    # 报告文件名
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # 基础pytest参数
    pytest_args = [
        test_path,
        "-v",  # 详细输出
        "-s",  # 显示print输出
        f"--env={env}",
    ]
    
    # 并行执行
    if parallel > 1:
        pytest_args.extend(["-n", str(parallel)])
    
    # 生成HTML报告
    if report_type == "html":
        report_file = os.path.join(Config.REPORT_DIR, f"report_{timestamp}.html")
        pytest_args.extend([
            "--html", report_file,
            "--self-contained-html",  # 独立HTML文件
            "--capture=sys",  # 捕获系统输出
        ])
        print(f"HTML报告将生成至: {report_file}")
    
    # 生成Allure报告
    elif report_type == "allure":
        allure_results = os.path.join(Config.REPORT_DIR, "allure-results")
        allure_report = os.path.join(Config.REPORT_DIR, "allure-report")
        
        if not os.path.exists(allure_results):
            os.makedirs(allure_results)
        
        pytest_args.extend([
            "--alluredir", allure_results,
            "--clean-alluredir",
        ])
        
        print(f"Allure结果目录: {allure_results}")
        print(f"生成Allure报告请运行: allure generate {allure_results} -o {allure_report} --clean")
    
    # 同时生成两种报告
    elif report_type == "both":
        report_file = os.path.join(Config.REPORT_DIR, f"report_{timestamp}.html")
        allure_results = os.path.join(Config.REPORT_DIR, "allure-results")
        
        if not os.path.exists(allure_results):
            os.makedirs(allure_results)
        
        pytest_args.extend([
            "--html", report_file,
            "--self-contained-html",
            "--alluredir", allure_results,
            "--clean-alluredir",
        ])
        
        print(f"HTML报告: {report_file}")
        print(f"Allure结果: {allure_results}")
    
    # 执行测试
    print(f"\n{'='*60}")
    print(f"开始执行测试...")
    print(f"测试环境: {env}")
    print(f"报告类型: {report_type}")
    print(f"{'='*60}\n")
    
    exit_code = pytest.main(pytest_args)
    
    print(f"\n{'='*60}")
    if exit_code == 0:
        print("✓ 所有测试通过!")
    else:
        print(f"✗ 测试失败，退出码: {exit_code}")
    print(f"{'='*60}\n")
    
    return exit_code

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="API自动化测试框架")
    parser.add_argument("--path", type=str, default=None, help="测试用例路径")
    parser.add_argument("--env", type=str, default="test", 
                       choices=["test", "staging", "prod"], help="测试环境")
    parser.add_argument("--report", type=str, default="html",
                       choices=["html", "allure", "both"], help="报告类型")
    parser.add_argument("--parallel", type=int, default=1, help="并行执行数量")
    
    args = parser.parse_args()
    
    # 设置环境变量
    os.environ["TEST_ENV"] = args.env
    
    # 运行测试
    sys.exit(run_tests(args.path, args.env, args.report, args.parallel))