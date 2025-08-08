#!/usr/bin/env node
/**
 * Cursor Chat History Cleaner
 * Processes exported chat history to filter, clean, and organize conversations.
 */

const fs = require('fs');
const path = require('path');
const { program } = require('commander');

class ChatHistoryCleaner {
    constructor() {
        this.outputDir = path.join(process.cwd(), 'cleaned_chats');
        this.ensureOutputDir();
    }

    ensureOutputDir() {
        if (!fs.existsSync(this.outputDir)) {
            fs.mkdirSync(this.outputDir, { recursive: true });
        }
    }

    /**
     * Load and parse exported chat data
     */
    loadChatData(inputFile) {
        try {
            const data = fs.readFileSync(inputFile, 'utf8');
            return JSON.parse(data);
        } catch (error) {
            console.error(`Error loading chat data from ${inputFile}:`, error.message);
            return null;
        }
    }

    /**
     * Clean markdown formatting from text
     */
    cleanMarkdown(text) {
        if (!text || typeof text !== 'string') return text;

        return text
            // Remove code blocks but preserve content
            .replace(/```[\s\S]*?```/g, (match) => {
                // Extract code content and format it cleanly
                const codeContent = match.replace(/```[\w]*\n?/, '').replace(/```$/, '');
                return `\n[CODE BLOCK]\n${codeContent.trim()}\n[/CODE BLOCK]\n`;
            })
            // Remove inline code markers
            .replace(/`([^`]+)`/g, '$1')
            // Remove bold/italic markers
            .replace(/\*\*([^*]+)\*\*/g, '$1')
            .replace(/\*([^*]+)\*/g, '$1')
            // Remove headers
            .replace(/^#{1,6}\s+/gm, '')
            // Remove links but keep text
            .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')
            // Remove HTML tags
            .replace(/<[^>]+>/g, '')
            // Clean up excessive whitespace
            .replace(/\n\s*\n\s*\n/g, '\n\n')
            .trim();
    }

    /**
     * Extract code snippets from text
     */
    extractCodeSnippets(text) {
        if (!text || typeof text !== 'string') return [];

        const codeBlocks = [];
        const codeBlockRegex = /```[\s\S]*?```/g;
        let match;

        while ((match = codeBlockRegex.exec(text)) !== null) {
            const codeContent = match[0]
                .replace(/```[\w]*\n?/, '')
                .replace(/```$/, '')
                .trim();
            
            if (codeContent) {
                codeBlocks.push(codeContent);
            }
        }

        return codeBlocks;
    }

    /**
     * Check if text contains relevant keywords
     */
    containsKeywords(text, keywords) {
        if (!keywords || keywords.length === 0) return true;
        
        const lowerText = text.toLowerCase();
        return keywords.some(keyword => 
            lowerText.includes(keyword.toLowerCase())
        );
    }

    /**
     * Filter conversations based on relevance
     */
    filterConversations(results, keywords, minLength = 10) {
        return results.filter(result => {
            // Convert result data to string for analysis
            const dataStr = JSON.stringify(result.data).toLowerCase();
            
            // Check if it contains relevant keywords
            if (!this.containsKeywords(dataStr, keywords)) {
                return false;
            }

            // Check if it has substantial content
            const content = this.extractContent(result.data);
            if (content.length < minLength) {
                return false;
            }

            return true;
        });
    }

    /**
     * Extract meaningful content from result data
     */
    extractContent(data) {
        if (typeof data === 'string') return data;
        if (typeof data === 'object' && data !== null) {
            // Look for common content fields
            const contentFields = ['content', 'message', 'text', 'body', 'value'];
            for (const field of contentFields) {
                if (data[field] && typeof data[field] === 'string') {
                    return data[field];
                }
            }
            // If no specific field found, stringify the whole object
            return JSON.stringify(data);
        }
        return '';
    }

    /**
     * Group conversations by workspace and topic
     */
    groupConversations(filteredResults) {
        const groups = {};

        filteredResults.forEach(result => {
            const workspace = result.workspace || 'unknown';
            const table = result.table || 'unknown';
            
            if (!groups[workspace]) {
                groups[workspace] = {};
            }
            
            if (!groups[workspace][table]) {
                groups[workspace][table] = [];
            }
            
            groups[workspace][table].push(result);
        });

        return groups;
    }

    /**
     * Generate summary statistics
     */
    generateSummary(filteredResults, originalCount) {
        const codeSnippets = [];
        const conversations = [];

        filteredResults.forEach(result => {
            const content = this.extractContent(result.data);
            const cleanedContent = this.cleanMarkdown(content);
            
            conversations.push({
                workspace: result.workspace,
                table: result.table,
                timestamp: result.timestamp,
                content: cleanedContent,
                original: content
            });

            // Extract code snippets
            const snippets = this.extractCodeSnippets(content);
            codeSnippets.push(...snippets.map(snippet => ({
                workspace: result.workspace,
                table: result.table,
                timestamp: result.timestamp,
                code: snippet
            })));
        });

        return {
            totalOriginal: originalCount,
            totalFiltered: filteredResults.length,
            totalConversations: conversations.length,
            totalCodeSnippets: codeSnippets.length,
            conversations,
            codeSnippets
        };
    }

    /**
     * Export cleaned data to files
     */
    exportCleanedData(summary, outputPrefix = 'cleaned') {
        const timestamp = new Date().toISOString().replace(/[:.]/g, '-');
        const baseFilename = `${outputPrefix}_${timestamp}`;

        // Export conversations
        const conversationsFile = path.join(this.outputDir, `${baseFilename}_conversations.json`);
        fs.writeFileSync(conversationsFile, JSON.stringify(summary.conversations, null, 2));
        console.log(`Exported ${summary.conversations.length} conversations to: ${conversationsFile}`);

        // Export code snippets
        const codeSnippetsFile = path.join(this.outputDir, `${baseFilename}_code_snippets.json`);
        fs.writeFileSync(codeSnippetsFile, JSON.stringify(summary.codeSnippets, null, 2));
        console.log(`Exported ${summary.codeSnippets.length} code snippets to: ${codeSnippetsFile}`);

        // Export summary
        const summaryFile = path.join(this.outputDir, `${baseFilename}_summary.json`);
        const summaryData = {
            export_timestamp: new Date().toISOString(),
            total_original: summary.totalOriginal,
            total_filtered: summary.totalFiltered,
            total_conversations: summary.totalConversations,
            total_code_snippets: summary.totalCodeSnippets,
            files: {
                conversations: conversationsFile,
                code_snippets: codeSnippetsFile
            }
        };
        fs.writeFileSync(summaryFile, JSON.stringify(summaryData, null, 2));
        console.log(`Exported summary to: ${summaryFile}`);

        // Export as text files for easy reading
        const conversationsTextFile = path.join(this.outputDir, `${baseFilename}_conversations.txt`);
        let conversationsText = '';
        summary.conversations.forEach((conv, index) => {
            conversationsText += `=== Conversation ${index + 1} ===\n`;
            conversationsText += `Workspace: ${conv.workspace}\n`;
            conversationsText += `Table: ${conv.table}\n`;
            conversationsText += `Timestamp: ${conv.timestamp}\n`;
            conversationsText += `Content:\n${conv.content}\n\n`;
        });
        fs.writeFileSync(conversationsTextFile, conversationsText);
        console.log(`Exported conversations as text to: ${conversationsTextFile}`);

        const codeTextFile = path.join(this.outputDir, `${baseFilename}_code_snippets.txt`);
        let codeText = '';
        summary.codeSnippets.forEach((snippet, index) => {
            codeText += `=== Code Snippet ${index + 1} ===\n`;
            codeText += `Workspace: ${snippet.workspace}\n`;
            codeText += `Table: ${snippet.table}\n`;
            codeText += `Timestamp: ${snippet.timestamp}\n`;
            codeText += `Code:\n${snippet.code}\n\n`;
        });
        fs.writeFileSync(codeTextFile, codeText);
        console.log(`Exported code snippets as text to: ${codeTextFile}`);

        return {
            conversations: conversationsFile,
            codeSnippets: codeSnippetsFile,
            summary: summaryFile,
            conversationsText: conversationsTextFile,
            codeText: codeTextFile
        };
    }

    /**
     * Main processing function
     */
    processChatHistory(inputFile, keywords = [], minLength = 10, outputPrefix = 'cleaned') {
        console.log(`Processing chat history from: ${inputFile}`);
        
        // Load data
        const chatData = this.loadChatData(inputFile);
        if (!chatData || !chatData.results) {
            console.error('Invalid chat data format');
            return null;
        }

        console.log(`Loaded ${chatData.results.length} results`);

        // Filter conversations
        const filteredResults = this.filterConversations(chatData.results, keywords, minLength);
        console.log(`Filtered to ${filteredResults.length} relevant results`);

        // Generate summary
        const summary = this.generateSummary(filteredResults, chatData.results.length);
        
        // Export cleaned data
        const outputFiles = this.exportCleanedData(summary, outputPrefix);
        
        console.log('\n=== Processing Summary ===');
        console.log(`Original results: ${summary.totalOriginal}`);
        console.log(`Filtered results: ${summary.totalFiltered}`);
        console.log(`Conversations: ${summary.totalConversations}`);
        console.log(`Code snippets: ${summary.totalCodeSnippets}`);
        
        return outputFiles;
    }
}

// CLI setup
program
    .name('clean_history.js')
    .description('Clean and process exported Cursor chat history')
    .version('1.0.0');

program
    .command('process')
    .description('Process exported chat history')
    .argument('<input-file>', 'Path to exported chat JSON file')
    .option('-k, --keywords <keywords>', 'Comma-separated keywords to filter by')
    .option('-m, --min-length <length>', 'Minimum content length to include', '10')
    .option('-o, --output-prefix <prefix>', 'Output file prefix', 'cleaned')
    .action((inputFile, options) => {
        const cleaner = new ChatHistoryCleaner();
        
        const keywords = options.keywords ? options.keywords.split(',').map(k => k.trim()) : [];
        const minLength = parseInt(options.minLength);
        
        console.log('Starting chat history processing...');
        console.log(`Input file: ${inputFile}`);
        console.log(`Keywords: ${keywords.length > 0 ? keywords.join(', ') : 'none (all results included)'}`);
        console.log(`Minimum length: ${minLength}`);
        
        const result = cleaner.processChatHistory(inputFile, keywords, minLength, options.outputPrefix);
        
        if (result) {
            console.log('\nProcessing completed successfully!');
            console.log('Check the cleaned_chats directory for output files.');
        } else {
            console.error('Processing failed.');
            process.exit(1);
        }
    });

program
    .command('list')
    .description('List available exported chat files')
    .argument('[directory]', 'Directory to search in', './exported_chats')
    .action((directory) => {
        try {
            const files = fs.readdirSync(directory)
                .filter(file => file.endsWith('.json'))
                .map(file => path.join(directory, file));
            
            if (files.length === 0) {
                console.log(`No JSON files found in ${directory}`);
                return;
            }
            
            console.log(`Found ${files.length} exported chat files:`);
            files.forEach(file => {
                const stats = fs.statSync(file);
                console.log(`  ${file} (${stats.size} bytes, ${stats.mtime.toISOString()})`);
            });
        } catch (error) {
            console.error(`Error listing files in ${directory}:`, error.message);
        }
    });

// If no command is provided, show help
if (process.argv.length === 2) {
    program.help();
}

program.parse();
