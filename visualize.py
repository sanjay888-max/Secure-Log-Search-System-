import matplotlib.pyplot as plt
import seaborn as sns
import json
import os
from collections import Counter

def create_visualizations(plaintext_entries, enc_entries, index, metrics_data):
    """Create comprehensive visualizations for the secure log system"""
    
    # Set style
    plt.style.use('seaborn-v0_8')
    sns.set_palette("husl")
    
    # Create figure with subplots
    fig = plt.figure(figsize=(16, 12))
    fig.suptitle('Secure Log System - Comprehensive Analysis', fontsize=16, fontweight='bold')
    
    # 1. Storage Analysis
    ax1 = plt.subplot(2, 3, 1)
    storage_data = [
        metrics_data['plaintext_size'],
        metrics_data['encrypted_size'],
        metrics_data['index_size']
    ]
    labels = ['Original', 'Encrypted', 'Index']
    colors = ['#3498db', '#e74c3c', '#f39c12']
    
    bars = ax1.bar(labels, storage_data, color=colors, alpha=0.8)
    ax1.set_title('Storage Analysis (bytes)', fontweight='bold')
    ax1.set_ylabel('Size (bytes)')
    
    # Add value labels on bars
    for bar, value in zip(bars, storage_data):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + max(storage_data)*0.01,
                f'{value}', ha='center', va='bottom', fontweight='bold')
    
    # 2. Performance Metrics
    ax2 = plt.subplot(2, 3, 2)
    perf_metrics = ['Search Time', 'Decryption Time']
    perf_values = [metrics_data['search_time'], metrics_data['decryption_time']]
    
    bars = ax2.bar(perf_metrics, perf_values, color=['#2ecc71', '#9b59b6'], alpha=0.8)
    ax2.set_title('Performance Metrics (ms)', fontweight='bold')
    ax2.set_ylabel('Time (ms)')
    
    for bar, value in zip(bars, perf_values):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + max(perf_values)*0.01,
                f'{value:.2f}', ha='center', va='bottom', fontweight='bold')
    
    # 3. Access Control Distribution
    ax3 = plt.subplot(2, 3, 3)
    admin_count = sum(1 for _, key_id in enc_entries if key_id == 'key_admin')
    operator_count = sum(1 for _, key_id in enc_entries if key_id == 'key_operator')
    
    sizes = [admin_count, operator_count]
    labels = ['Admin Level', 'Operator Level']
    colors = ['#e74c3c', '#2ecc71']
    
    wedges, texts, autotexts = ax3.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%',
                                      startangle=90, textprops={'fontweight': 'bold'})
    ax3.set_title('Access Control Distribution', fontweight='bold')
    
    # 4. Encryption Overhead Analysis
    ax4 = plt.subplot(2, 3, 4)
    overhead_pct = ((metrics_data['encrypted_size'] - metrics_data['plaintext_size']) / 
                   metrics_data['plaintext_size']) * 100
    
    categories = ['Original Size', 'Encryption Overhead']
    values = [100, overhead_pct]
    colors = ['#3498db', '#e74c3c']
    
    bars = ax4.bar(categories, values, color=colors, alpha=0.8)
    ax4.set_title('Encryption Overhead (%)', fontweight='bold')
    ax4.set_ylabel('Percentage')
    
    for bar, value in zip(bars, values):
        ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + max(values)*0.01,
                f'{value:.1f}%', ha='center', va='bottom', fontweight='bold')
    
    # 5. Index Efficiency
    ax5 = plt.subplot(2, 3, 5)
    total_keywords = len(index)
    entries_per_keyword = sum(len(entries) for entries in index.values()) / total_keywords if total_keywords > 0 else 0
    
    efficiency_data = [total_keywords, entries_per_keyword, len(plaintext_entries)]
    efficiency_labels = ['Keywords', 'Avg Entries/Keyword', 'Total Entries']
    
    bars = ax5.bar(efficiency_labels, efficiency_data, color=['#f39c12', '#9b59b6', '#1abc9c'], alpha=0.8)
    ax5.set_title('Index Efficiency', fontweight='bold')
    ax5.set_ylabel('Count')
    
    for bar, value in zip(bars, efficiency_data):
        ax5.text(bar.get_x() + bar.get_width()/2, bar.get_height() + max(efficiency_data)*0.01,
                f'{value:.1f}', ha='center', va='bottom', fontweight='bold')
    
    # 6. System Overview Metrics
    ax6 = plt.subplot(2, 3, 6)
    
    # Create a summary text box
    summary_text = f"""
    === System Metrics Summary ===
    
    Total Entries: {len(plaintext_entries)}
    Admin Entries: {admin_count}
    Operator Entries: {operator_count}
    
    Storage Overhead: {overhead_pct:.1f}%
    Index Size: {metrics_data['index_size']/1024:.2f} KB
    
    Search Time: {metrics_data['search_time']:.2f} ms
    Decryption Time: {metrics_data['decryption_time']:.2f} ms
    
    Index Keywords: {total_keywords}
    Avg Entries/Keyword: {entries_per_keyword:.1f}
    """
    
    ax6.text(0.05, 0.95, summary_text, transform=ax6.transAxes, fontsize=10,
            verticalalignment='top', fontfamily='monospace',
            bbox=dict(boxstyle='round', facecolor='lightgray', alpha=0.8))
    ax6.set_xlim(0, 1)
    ax6.set_ylim(0, 1)
    ax6.axis('off')
    ax6.set_title('System Overview', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('secure_log_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"[INFO] Visualization saved as 'secure_log_analysis.png'")

def create_search_visualization(keyword, results, search_time, role):
    """Create visualization for search results"""
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle(f'Search Results for "{keyword}" (Role: {role})', fontsize=14, fontweight='bold')
    
    # Search Results Count
    ax1.bar(['Results Found'], [len(results)], color='#2ecc71', alpha=0.8, width=0.5)
    ax1.set_title('Search Results Count', fontweight='bold')
    ax1.set_ylabel('Number of Results')
    ax1.text(0, len(results) + 0.1, f'{len(results)}', ha='center', va='bottom', fontweight='bold')
    
    # Search Performance
    ax2.bar(['Search Time'], [search_time], color='#3498db', alpha=0.8, width=0.5)
    ax2.set_title('Search Performance', fontweight='bold')
    ax2.set_ylabel('Time (ms)')
    ax2.text(0, search_time + search_time*0.05, f'{search_time:.2f} ms', ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(f'search_results_{keyword}_{role}.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"[INFO] Search visualization saved as 'search_results_{keyword}_{role}.png'")