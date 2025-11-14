export const LoadingOverlay = ({ isLoading, message = 'Loading...' }: { isLoading: boolean, message: string }) => {
    if (!isLoading) return null;

    return (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/40 backdrop-blur-sm">
            <div className=" bg-white rounded-md shadow-2xl p-8 flex flex-col items-center space-y-4 max-w-sm mx-4">
                {/* Spinner */}
                <div className="relative w-16 h-16">
                    <div className="absolute inset-0 border-4 border-gray-200 rounded-full"></div>
                    <div className="absolute inset-0 border-4 border-amber-500 rounded-full border-t-transparent animate-spin"></div>
                </div>

                {/* Message */}
                <p className="text-gray-700 font-medium text-lg">{message}</p>

                {/* Animated dots */}
                <div className="flex space-x-2">
                    <div className="w-2 h-2 bg-linear-to-tl from-orange-600 to-yellow-400 rounded-full animate-bounce" style={{ animationDelay: '0ms' }}></div>
                    <div className="w-2 h-2 bg-linear-to-tl from-orange-600 to-yellow-400 rounded-full animate-bounce" style={{ animationDelay: '150ms' }}></div>
                    <div className="w-2 h-2 bg-linear-to-tl from-orange-600 to-yellow-400 rounded-full animate-bounce" style={{ animationDelay: '300ms' }}></div>
                </div>
            </div>
        </div>
    );
};