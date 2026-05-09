import React from "react";
export default class ErrorBoundary extends React.Component {
  state = { error: null };
  static getDerivedStateFromError(error) { return { error }; }
  render() {
    if (this.state.error) return <div className="p-4 text-red-700">Error: {this.state.error.message}</div>;
    return this.props.children;
  }
}
