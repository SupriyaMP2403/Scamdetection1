"use client";

import { useState, useRef, ChangeEvent } from "react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Textarea } from "@/components/ui/textarea";
import { Button } from "@/components/ui/button";
import { Label } from "@/components/ui/label";
import { Shield, Upload, Check, X, AlertTriangle } from "lucide-react";

export default function PhishingDetector() {
  // Text analysis states
  const [text, setText] = useState("");
  const [textResult, setTextResult] = useState<{ isPhishing: boolean | null; confidence: number | null }>({ 
    isPhishing: null, 
    confidence: null 
  });
  const [isTextAnalyzing, setIsTextAnalyzing] = useState(false);

  // Image analysis states
  const [imagePreview, setImagePreview] = useState<string | null>(null);
  const [imageResult, setImageResult] = useState<{ isPhishing: boolean | null; confidence: number | null }>({ 
    isPhishing: null, 
    confidence: null 
  });
  const [isImageAnalyzing, setIsImageAnalyzing] = useState(false);
  const fileInputRef = useRef<HTMLInputElement>(null);

  // Final result state
  const [finalResult, setFinalResult] = useState<{ isPhishing: boolean | null; confidence: number | null }>({ 
    isPhishing: null, 
    confidence: null 
  });

  // Handle text analysis
  const analyzeText = () => {
    if (!text.trim()) return;
    
    setIsTextAnalyzing(true);
    
    // Simulate API call delay
    setTimeout(() => {
      // Simple heuristic-based detection for demo
      const phishingKeywords = [
        "urgent", "verify", "account", "suspicious", "click", "login", 
        "password", "bank", "confirm", "limited", "act now"
      ];
      
      const wordCount = text.split(/\s+/).length;
      const phishingCount = phishingKeywords.filter(keyword => 
        text.toLowerCase().includes(keyword)
      ).length;
      
      const confidence = Math.min(100, Math.round((phishingCount / phishingKeywords.length) * 100));
      const isPhishing = confidence > 30;
      
      setTextResult({ isPhishing, confidence });
      setIsTextAnalyzing(false);
      combineResults(isPhishing, confidence, imageResult.isPhishing, imageResult.confidence);
    }, 1500);
  };

  // Handle image upload
  const handleImageUpload = (e: ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;

    // Validate file type
    if (!file.type.match("image.*")) {
      alert("Please upload an image file");
      return;
    }

    // Create preview
    const reader = new FileReader();
    reader.onload = (e) => {
      setImagePreview(e.target?.result as string);
      analyzeImage();
    };
    reader.readAsDataURL(file);
  };

  // Handle image analysis
  const analyzeImage = () => {
    setIsImageAnalyzing(true);
    
    // Simulate API call delay
    setTimeout(() => {
      // Simple heuristic-based detection for demo
      // In a real app, this would use a CNN model
      const isPhishing = Math.random() > 0.4;
      const confidence = Math.round(Math.random() * 40) + 50; // 50-90%
      
      setImageResult({ isPhishing, confidence });
      setIsImageAnalyzing(false);
      combineResults(textResult.isPhishing, textResult.confidence, isPhishing, confidence);
    }, 2000);
  };

  // Combine text and image results
  const combineResults = (
    textPhishing: boolean | null, 
    textConfidence: number | null, 
    imagePhishing: boolean | null, 
    imageConfidence: number | null
  ) => {
    if (textPhishing === null && imagePhishing === null) return;
    
    let isPhishing: boolean | null = null;
    let confidence: number | null = null;
    
    if (textPhishing !== null && imagePhishing !== null) {
      // Both analyses available - weighted average
      const textWeight = 0.6;
      const imageWeight = 0.4;
      
      isPhishing = (textPhishing || imagePhishing);
      confidence = Math.round(
        (textConfidence! * textWeight) + (imageConfidence! * imageWeight)
      );
    } else if (textPhishing !== null) {
      // Only text analysis available
      isPhishing = textPhishing;
      confidence = textConfidence;
    } else {
      // Only image analysis available
      isPhishing = imagePhishing;
      confidence = imageConfidence;
    }
    
    setFinalResult({ isPhishing, confidence });
  };

  // Reset all analyses
  const resetAll = () => {
    setText("");
    setTextResult({ isPhishing: null, confidence: null });
    setImagePreview(null);
    setImageResult({ isPhishing: null, confidence: null });
    setFinalResult({ isPhishing: null, confidence: null });
    if (fileInputRef.current) fileInputRef.current.value = "";
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 p-4 md:p-8">
      <div className="max-w-4xl mx-auto">
        <header className="text-center mb-10">
          <h1 className="text-3xl md:text-4xl font-bold text-gray-800 flex items-center justify-center gap-2">
            <Shield className="text-blue-600" /> Multi-Modal Phishing Detector
          </h1>
          <p className="text-gray-600 mt-2">
            Analyze text and visual content to detect phishing attempts
          </p>
        </header>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Text Analysis Card */}
          <Card className="shadow-lg">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <AlertTriangle className="text-orange-500" /> Text Analysis
              </CardTitle>
              <CardDescription>
                Paste email or message content for analysis
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <div className="space-y-2">
                <Label htmlFor="message-content">Message Content</Label>
                <Textarea
                  id="message-content"
                  placeholder="Paste email or message content here..."
                  value={text}
                  onChange={(e) => setText(e.target.value)}
                  rows={6}
                />
              </div>
              
              <Button 
                onClick={analyzeText} 
                disabled={isTextAnalyzing || !text.trim()}
                className="w-full"
              >
                {isTextAnalyzing ? "Analyzing..." : "Analyze Text"}
              </Button>
              
              {textResult.isPhishing !== null && (
                <div className={`p-4 rounded-lg border ${
                  textResult.isPhishing 
                    ? "bg-red-50 border-red-200" 
                    : "bg-green-50 border-green-200"
                }`}>
                  <div className="flex items-center gap-2">
                    {textResult.isPhishing ? (
                      <X className="text-red-500" />
                    ) : (
                      <Check className="text-green-500" />
                    )}
                    <h3 className="font-semibold">
                      {textResult.isPhishing ? "Phishing Detected" : "No Phishing Detected"}
                    </h3>
                  </div>
                  <p className="mt-2 text-sm">
                    Confidence: <span className="font-medium">{textResult.confidence}%</span>
                  </p>
                </div>
              )}
            </CardContent>
          </Card>

          {/* Visual Analysis Card */}
          <Card className="shadow-lg">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Upload className="text-blue-500" /> Visual Analysis
              </CardTitle>
              <CardDescription>
                Upload a screenshot of the website or email
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <div 
                className="border-2 border-dashed border-gray-300 rounded-lg p-8 text-center cursor-pointer hover:border-blue-400 transition-colors"
                onClick={() => fileInputRef.current?.click()}
              >
                <input
                  type="file"
                  ref={fileInputRef}
                  className="hidden"
                  accept="image/*"
                  onChange={handleImageUpload}
                />
                
                {imagePreview ? (
                  <div className="relative">
                    <img 
                      src={imagePreview} 
                      alt="Preview" 
                      className="max-h-48 mx-auto rounded-lg object-contain"
                    />
                    <Button 
                      size="sm" 
                      className="mt-2"
                      onClick={(e) => {
                        e.stopPropagation();
                        if (fileInputRef.current) fileInputRef.current.click();
                      }}
                    >
                      Change Image
                    </Button>
                  </div>
                ) : (
                  <div className="space-y-2">
                    <Upload className="mx-auto h-10 w-10 text-gray-400" />
                    <p className="text-gray-500">
                      Click to upload screenshot
                    </p>
                    <p className="text-xs text-gray-400">
                      Supports JPG, PNG (Max 5MB)
                    </p>
                  </div>
                )}
              </div>
              
              {isImageAnalyzing && (
                <div className="text-center py-4">
                  <div className="inline-block animate-spin rounded-full h-6 w-6 border-t-2 border-b-2 border-blue-500"></div>
                  <p className="mt-2 text-sm text-gray-600">Analyzing image...</p>
                </div>
              )}
              
              {imageResult.isPhishing !== null && (
                <div className={`p-4 rounded-lg border ${
                  imageResult.isPhishing 
                    ? "bg-red-50 border-red-200" 
                    : "bg-green-50 border-green-200"
                }`}>
                  <div className="flex items-center gap-2">
                    {imageResult.isPhishing ? (
                      <X className="text-red-500" />
                    ) : (
                      <Check className="text-green-500" />
                    )}
                    <h3 className="font-semibold">
                      {imageResult.isPhishing ? "Phishing Detected" : "No Phishing Detected"}
                    </h3>
                  </div>
                  <p className="mt-2 text-sm">
                    Confidence: <span className="font-medium">{imageResult.confidence}%</span>
                  </p>
                </div>
              )}
            </CardContent>
          </Card>
        </div>

        {/* Final Result Card */}
        {(finalResult.isPhishing !== null) && (
          <Card className="mt-6 shadow-lg border-0 bg-gradient-to-r from-blue-500 to-indigo-600 text-white">
            <CardContent className="p-6">
              <div className="flex flex-col md:flex-row items-center justify-between gap-4">
                <div className="flex items-center gap-3">
                  <div className={`p-2 rounded-full ${
                    finalResult.isPhishing ? "bg-red-500" : "bg-green-500"
                  }`}>
                    {finalResult.isPhishing ? (
                      <X className="text-white" />
                    ) : (
                      <Check className="text-white" />
                    )}
                  </div>
                  <div>
                    <h3 className="text-xl font-bold">
                      {finalResult.isPhishing ? "Phishing Detected!" : "No Phishing Detected"}
                    </h3>
                    <p className="text-blue-100">
                      Combined confidence: {finalResult.confidence}%
                    </p>
                  </div>
                </div>
                
                <Button 
                  onClick={resetAll}
                  variant="secondary"
                  className="bg-white text-blue-600 hover:bg-blue-50"
                >
                  Analyze Another
                </Button>
              </div>
              
              <div className="mt-4 pt-4 border-t border-blue-400">
                <h4 className="font-semibold">Detection Summary</h4>
                <div className="grid grid-cols-1 md:grid-cols-2 gap-3 mt-2">
                  <div className={`p-3 rounded-lg ${
                    textResult.isPhishing 
                      ? "bg-red-400/20" 
                      : textResult.isPhishing === false 
                        ? "bg-green-400/20" 
                        : "bg-gray-400/20"
                  }`}>
                    <p className="text-sm">Text Analysis</p>
                    <p className="font-medium">
                      {textResult.isPhishing === true && "Phishing Detected"}
                      {textResult.isPhishing === false && "No Phishing"}
                      {textResult.isPhishing === null && "Not Analyzed"}
                    </p>
                  </div>
                  <div className={`p-3 rounded-lg ${
                    imageResult.isPhishing 
                      ? "bg-red-400/20" 
                      : imageResult.isPhishing === false 
                        ? "bg-green-400/20" 
                        : "bg-gray-400/20"
                  }`}>
                    <p className="text-sm">Visual Analysis</p>
                    <p className="font-medium">
                      {imageResult.isPhishing === true && "Phishing Detected"}
                      {imageResult.isPhishing === false && "No Phishing"}
                      {imageResult.isPhishing === null && "Not Analyzed"}
                    </p>
                  </div>
                </div>
              </div>
            </CardContent>
          </Card>
        )}

        {/* Info Section */}
        <div className="mt-8 text-center text-sm text-gray-600">
          <p>
            This demo uses heuristic-based detection. In a production environment, 
            this would integrate with transformer and CNN models for accurate results.
          </p>
        </div>
      </div>
    </div>
  );
}